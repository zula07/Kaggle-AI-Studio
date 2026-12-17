#![windows_subsystem = "windows"]
use serde_json::Value;
use std::{
    io::{BufRead, BufReader, Write},
    os::windows::process::CommandExt,
    process::{Command, Stdio},
};
use tao::{
    dpi::LogicalSize,
    event::{Event, WindowEvent},
    event_loop::{ControlFlow, EventLoopBuilder},
    window::WindowBuilder,
};
use wry::{NewWindowResponse, WebViewBuilder};

enum Message {
    Command(String),
    Output(String),
    End,
}

fn main() {
    if let Some(local) = std::env::var_os("LOCALAPPDATA") {
        std::env::set_var(
            "WEBVIEW2_USER_DATA_FOLDER",
            std::path::PathBuf::from(local).join("KaggleAIStudio/WebView2"),
        );
    }
    let el = EventLoopBuilder::<Message>::with_user_event().build();
    let smoke = std::env::args().any(|v| v == "--smoke");
    let window = WindowBuilder::new()
        .with_title("Kaggle AI Studio  •  Preview")
        .with_inner_size(LogicalSize::new(1140., 780.))
        .with_min_inner_size(LogicalSize::new(875., 640.))
        .with_visible(!smoke)
        .build(&el)
        .unwrap();
    let ipc = el.create_proxy();
    let view = WebViewBuilder::new()
        .with_html(
            include_str!("index.html").replace("/* LANGUAGE_DATA */", include_str!("language.js")),
        )
        .with_devtools(false)
        .with_navigation_handler(|u| u == "about:blank" || u.starts_with("data:text/html"))
        .with_new_window_req_handler(|_, _| NewWindowResponse::Deny)
        .with_ipc_handler(move |req| {
            let _ = ipc.send_event(Message::Command(req.body().to_owned()));
        })
        .build(&window)
        .unwrap();
    let tmp = tempfile::Builder::new()
        .prefix("studio-")
        .tempdir()
        .unwrap();
    let bin = tmp.path().join("studio-worker.exe");
    std::fs::write(&bin, include_bytes!("../dist/worker.exe")).unwrap();
    let mut proc = Command::new(bin)
        .creation_flags(0x08000000)
        .env("PYTHONUTF8", "1")
        .env("PYTHONIOENCODING", "utf-8")
        .stdin(Stdio::piped())
        .stdout(Stdio::piped())
        .stderr(Stdio::null())
        .spawn()
        .unwrap();
    let mut input = proc.stdin.take();
    let output = proc.stdout.take().unwrap();
    let proxy = el.create_proxy();
    std::thread::spawn(move || {
        for line in BufReader::new(output).lines().map_while(Result::ok) {
            if let Ok([kind, text]) = serde_json::from_str::<[String; 2]>(&line) {
                let msg = serde_json::to_string(&[kind, text]).unwrap();
                if proxy.send_event(Message::Output(msg)).is_err() {
                    return;
                }
            }
        }
        let _ = proxy.send_event(Message::End);
    });
    let mut loaded = false;
    let mut backlog = Vec::new();
    let mut temp = Some(tmp);
    let mut closing = false;
    el.run(move |event, _, flow| {
        *flow = ControlFlow::Wait;
        let _keep_open = &window;
        match event {
            Event::WindowEvent {
                event: WindowEvent::CloseRequested,
                ..
            } => {
                let _ = view.evaluate_script("requestClose()");
            }
            Event::UserEvent(Message::Command(msg)) => {
                let Ok(obj) = serde_json::from_str::<Value>(&msg) else {
                    return;
                };
                match obj["action"].as_str().unwrap_or("") {
                    "loaded" => {
                        loaded = true;
                        for row in backlog.drain(..) {
                            let _ = view.evaluate_script(&format!("receive({row})"));
                        }
                    }
                    "exit" => {
                        closing = true;
                        input.take();
                        if proc.try_wait().ok().flatten().is_some() {
                            temp.take();
                            *flow = ControlFlow::Exit;
                        }
                    }
                    "open" => {
                        let url = obj["url"].as_str().unwrap_or("");
                        if (url == "https://www.kaggle.com/settings/api"
                            || url == "https://www.kaggle.com/code"
                            || url.starts_with("https://www.kaggle.com/code/"))
                            && url
                                .bytes()
                                .all(|c| c.is_ascii_alphanumeric() || b"-_:./".contains(&c))
                        {
                            let _ = Command::new("explorer.exe").arg(url).spawn();
                        }
                    }
                    "smoke" if smoke => {
                        let _ = view.evaluate_script("try{smokeCatalog()}catch(e){post('failed')}");
                    }
                    "failed" if smoke => std::process::exit(2),
                    "language" | "outputs" | "search" | "check" | "start" | "stop" | "forget"
                    | "chat" | "clear" | "claude" => {
                        if let Some(pipe) = input.as_mut() {
                            let _ = writeln!(pipe, "{}", obj);
                        }
                    }
                    _ => (),
                }
            }
            Event::UserEvent(Message::Output(msg)) => {
                if loaded {
                    let _ = view.evaluate_script(&format!("receive({msg})"));
                } else {
                    backlog.push(msg);
                }
            }
            Event::UserEvent(Message::End) => {
                let _ = proc.wait();
                temp.take();
                if closing {
                    *flow = ControlFlow::Exit;
                } else {
                    let _ = view.evaluate_script(
                        "receive(['error','Yerel işlem durdu. Uygulamayı yeniden açın.'])",
                    );
                }
            }
            _ => (),
        }
    });
}
