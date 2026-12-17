// Turkish source strings are the fallback. Only Studio-owned UI is translated.
// Never run user text, prompts or model responses through the message catalog.
const english = {
 "Hesap bağlı değil":"No account connected",
 "Kaggle hesabı":"Kaggle account",
 "Token al ↗":"Get token ↗",
 "API tokeni":"API token",
 "Doğrula":"Verify",
 "Bu bilgisayarda hatırla":"Remember on this PC",
 "Unut":"Forget",
 "Çalıştırma ayarları":"Session settings",
 "Hızlandırıcı":"Accelerator",
 "Görev":"Task",
 "Sohbet ve kod":"Chat and code",
 "Metinden video":"Text to video",
 "Metinden görsel":"Text to image",
 "Model ara…":"Search models…",
 "HF ara ↗":"Search HF ↗",
 "Aramayı Hugging Face'e gönder":"Send this query to Hugging Face",
 "Model kimliği":"Model ID",
 "kuruluş/model":"organization/model",
 "Araç ayrıştırıcı":"Tool parser",
 "Kapalı":"Off",
 "Bağlam uzunluğu":"Context length",
 "Hazır olunca Claude Code'u aç":"Open Claude Code when ready",
 "Kaggle'da görüntüle / durdur ↗":"View or stop on Kaggle ↗",
 "Çıktı klasörünü aç ↗":"Open output folder ↗",
 "Canlı günlük":"Live log",
 "Üretim":"Generate",
 "Sohbet":"Chat",
 "Temizle":"Clear",
 "Üretim komutu":"Prompt",
 "Örn. A sailboat passing a lighthouse at sunrise, soft golden reflections, slow camera pan":"Example: A sailboat passing a lighthouse at sunrise, soft golden reflections, slow camera pan",
 "Çözünürlük":"Resolution",
 "Kare sayısı":"Frames",
 "Adım":"Steps",
 "Tohum":"Seed",
 "Komutunuz özel Kaggle betiğinde saklanır. Hassas bilgi girmeyin. Model her çalışmada yeniden indirilir. İlk deneme için düşük çözünürlük ve az kare seçin.":"The private Kaggle script stores your prompt. Avoid sensitive information. Each run downloads the model again. Start with a low resolution and a short clip.",
 "Sohbet ayarları":"Chat settings",
 "Sistem talimatı":"System instruction",
 "Örn. Yanıtları Türkçe ver ve kodu açıkla.":"Example: Respond in English and explain the code.",
 "En fazla yanıt tokeni":"Max response tokens",
 "Model hazır olduğunda mesaj yazın. Yeni satır için Shift + Enter":"Message the model when ready. Shift + Enter for a new line.",
 "Gönder":"Send",
 "Haftalık kullanım":"Weekly usage",
 "Özel Hugging Face modeli":"Custom Hugging Face model",
 "Sonuç bulunamadı":"No results",
 "Özel model":"Custom model",
 "Özel Kaggle çalışması en fazla 2 saat kota kullanır. İstekler geçici Cloudflare tünelinden şifreli iletilir ve Kaggle’da işlenir.":"A private Kaggle job uses up to two hours of quota. Requests travel through an encrypted temporary Cloudflare tunnel and are processed on Kaggle.",
 "Tek seferlik GPU işi en fazla 2 saat kota kullanır. Çıktı tamamlanınca bilgisayara indirilir.":"One GPU job uses up to two hours of quota. Studio downloads the output when the job finishes.",
 "Özel model. Bağlam sınırı ve uyumluluk doğrulanmadı.":"Custom model. Context limit and compatibility are unverified.",
 "Deneysel · Tek GPU ve CPU belleği kullanılır.":"Experimental · Uses one GPU and system memory.",
 " YaRN etkin.":" YaRN enabled.",
 " Uzun bağlam daha fazla bellek gerektirir.":" Longer contexts require more memory.",
 " Tam ağırlıklar bu GPU belleğine sığmayabilir.":" Full weights may exceed GPU memory.",
 " 5B için L4 önerilir. Bellek yetersiz kalabilir.":" L4 recommended for 5B. Memory may be insufficient.",
 "■　Oturumu durdur":"■　Stop session",
 "■　Beklemeyi bırak":"■　Stop monitoring",
 "▶　Oturumu başlat":"▶　Start session",
 "▶　Video üret":"▶　Generate video",
 "▶　Görsel üret":"▶　Generate image",
 "Başlatılıyor":"Starting",
 "Çıktı hazır":"Output ready",
 "Beklemede":"Idle",
 "Yerel istemci hazır.":"Local client ready.",
 "İlk deneme için küçük bir model seçin. GPU ve TPU erişimi hesabınıza bağlıdır.":"Start with a small model. GPU and TPU availability depends on your account.",
 "Kayıtlı token":"Saved token",
 "Kaggle hesabı doğrulandı.":"Kaggle account verified.",
 "Hata":"Error",
 "Model hazır":"Model ready",
 "Uçtan uca yanıt doğrulandı.":"End-to-end response verified.",
 "Kota için Kaggle sayfasında oturumun bittiğini kontrol edin.":"Check that the session has ended on Kaggle to avoid further quota usage.",
 "Yerel izleme duracak. Kaggle çalışması devam edebilir. Kaggle sayfasından ayrıca durdurun.":"Stop local monitoring? The job may continue on Kaggle. Stop it on the Kaggle page as well.",
 "Durduruluyor":"Stopping",
 "Önce bir model seçin ve üretim komutu girin.":"Select a model and enter a prompt first.",
 "Kaggle tokeninizi girin.":"Enter your Kaggle token.",
 "Deneysel seçim. Model ve TPU desteği doğrulanmadı.":"Experimental selection. Model and TPU support are unverified.",
 "Oturumu kapatmak istiyor musunuz? Kaggle üzerinde çalışmanın durduğunu ayrıca kontrol edin.":"Close this session? Check that the job has stopped on Kaggle.",
 "Arama için en az iki karakter girin.":"Enter at least two characters to search.",
 "Doğrulanıyor":"Verifying",
 "Yükleniyor":"Uploading",
 "Bağlanıyor":"Connecting",
 "Sırada":"Queued",
 "Çalışıyor":"Running",
 "Çıktı indiriliyor":"Downloading output",
 "Dil tercihi kaydedilemedi.":"Could not save the language preference.",
 "Yerel işlem durdu. Uygulamayı yeniden açın.":"The local worker stopped. Reopen the app.",
 "Kaggle Settings → API bölümünden KGAT_ ile başlayan bir token girin.":"Enter a token starting with KGAT_ from Kaggle Settings → API.",
 "Kaggle tokeni reddedildi. Yeni bir API tokeni oluşturun.":"Kaggle rejected the token. Generate a new API token.",
 "Kaggle tokeni doğrulanamadı.":"Could not verify your Kaggle token.",
 "Kota bilgisi alınamadı. Kaggle üzerinden kontrol edin.":"Could not load usage. Check your quota on Kaggle.",
 "En az iki karakter yazın.":"Enter at least two characters.",
 "Çıktı indirilemedi. Kaggle Output bölümünü açın.":"Download failed. Open the Output tab on Kaggle.",
 "Kaggle çalışması bitti. Günlükleri kontrol edin.":"Kaggle job ended. Check the logs.",
 "Zaman aşımı. Kaggle oturumunu kontrol edin.":"Session timed out. Check Kaggle.",
 "Model hazır değil.":"The model is not ready.",
 "Boş yanıt. Bağlam veya çıktı sınırını kontrol edin.":"Empty response. Check the context or output limit.",
 "Tünel doğrulanamadı.":"Tunnel verification failed.",
 "Model testi başarısız.":"The model test failed.",
 "14 dakika işlem yapılmadı.":"No activity for 14 minutes.",
 "Kapatma isteği gönderildi. Kaggle durumunu kontrol edin.":"Shutdown requested. Check the status on Kaggle.",
 "Kaggle sayfasından oturumu durdurun.":"Stop the session on Kaggle.",
 "Donanım veya bağlam seçimi geçersiz.":"Invalid accelerator or context length.",
 "Araç ayrıştırıcı geçersiz.":"Invalid tool parser.",
 "Hugging Face model kimliği bekleniyor.":"Enter a Hugging Face model ID.",
 "Video ve görsel üretimi için NVIDIA GPU seçin.":"Choose an NVIDIA GPU for video and image generation.",
 "1–2000 karakterlik üretim komutu girin.":"Enter a prompt of 1–2,000 characters.",
 "Çözünürlük geçersiz.":"Invalid resolution.",
 "Kare sayısı geçersiz.":"Invalid frame count.",
 "CogVideoX için en fazla 49 kare seçin.":"Select up to 49 frames for CogVideoX.",
 "Adım veya tohum değeri geçersiz.":"Invalid steps or seed.",
 "Bu GPU seçimi Qwen4 35B tam ağırlıkları için yetersiz. Küçük bir model seçin.":"The selected GPU cannot fit full Qwen4 35B weights. Choose a smaller model.",
 "Kaggle yüklemesi başarısız.":"Kaggle upload failed.",
 "Donanım kontrol ediliyor":"Checking hardware",
 "vLLM kuruluyor":"Installing vLLM",
 "Donanım ve model denetleniyor":"Checking hardware and model",
 "Üretim başladı":"Generation started",
 "Çıktı kaydedildi":"Output saved",
 "Model yükleniyor":"Loading model",
 "CUDA GPU gerekli":"A CUDA GPU is required",
 "Cloudflared SHA256 kontrolu gecmedi":"Cloudflared SHA-256 verification failed",
 "vLLM baslatilamadi":"Failed to start vLLM"
}
let lang='tr'
const t=s=>lang==='en' && Object.hasOwn(english,s)?english[s]:s
const locale=()=>lang==='en'?'en-US':'tr-TR'
const templates=[
 [/^Modelin yapılandırılmış bağlam sınırı (\d+) token\.$/,'The configured context limit is $1 tokens.'],
 [/^(\d+) çevrimiçi sonuç\. Uyumluluk doğrulanmadı\.$/,'$1 online results. Compatibility unverified.'],
 [/^Dosya indirildi · /,'Downloaded · '],
 [/^Durum sorgusu yeniden denenecek\. /,'Retrying status check. '],
 [/^Claude Code açıldı\. /,'Opened Claude Code. '],
 [/^Claude Code başlatılamadı\. /,'Could not start Claude Code. '],
 [/^Model hatası /,'Model error '],
 [/^Model yükleniyor\. Boş disk \(GiB\) /,'Loading model. Free disk space (GiB) '],
 [/^Model yükleniyor /,'Loading model '],
 [/ — Hesabın eşzamanlı oturum sınırına ulaştı\. Kaggle üzerinde önceki işi kontrol et\. Pencereyi kapatmak uzaktaki işi durdurmaz\.$/,' — Your account reached the concurrent session limit. Check the previous job on Kaggle. Closing this window will not stop the remote job.']
]
function message(s){
 if(lang==='tr')return s
 if(t(s)!==s)return t(s)
 for(const [pattern,replacement] of templates)if(pattern.test(s))return s.replace(pattern,replacement)
 return s
}

// Capture static labels once, before the catalog and user data arrive.
const labels=[]
for(const el of document.querySelectorAll('label,h2,button,summary,small,option')){
 if(['start','account','task','count'].includes(el.id))continue
 for(const node of el.childNodes){
  if(node.nodeType===Node.TEXT_NODE && Object.hasOwn(english,node.data)){
   const key=node.data
   labels.push(()=>node.data=t(key))
  }
 }
}
for(const el of document.querySelectorAll('[placeholder],[title]')){
 for(const attr of ['placeholder','title']){
  const key=el.getAttribute(attr)
  if(key&&Object.hasOwn(english,key))labels.push(()=>el.setAttribute(attr,t(key)))
 }
}
function changeLanguage(value){
 lang=value==='en'?'en':'tr'
 document.documentElement.lang=lang
 $('language').value=lang
 for(const render of labels)render()
 if(!$('account').textContent.startsWith('@'))$('account').textContent=t('Hesap bağlı değil')
 $('key').placeholder=saved?t('Kayıtlı token'):'KGAT_…'
 for(const el of document.querySelectorAll('[data-message]'))el.textContent=message(el.dataset.message)
 for(const el of document.querySelectorAll('time'))el.textContent=new Date(el.dateTime).toLocaleTimeString(locale())
 for(const id of ['gpu','tpu'])if($(id).dataset.hours)usage(id,$(id).dataset.hours)
 state(currentState)
 renderTask()
 summary()
 controls()
}
function usage(id,s){
 $(id).dataset.hours=s
 $(id).textContent=lang==='en'?s.replace(/ sa$/,' h'):s.replaceAll('.',',')
}
