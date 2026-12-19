// Запрашиваем у браузера активную вкладку в текущем окне
chrome.tabs.query({ active: true, currentWindow: true }, function (tabs) {
  const currentTab = tabs[0];
  const url = currentTab.url;

  // Показываем текстовый URL под картинкой
  document.getElementById("url-display").innerText = url;

  // Генерируем QR-код через бесплатный публичный API
  const qrApiUrl = `https://api.qrserver.com/v1/create-qr-code/?size=180x180&data=${encodeURIComponent(url)}`;
  
  // Подставляем сформированную ссылку в тег <img>
  document.getElementById("qr-img").src = qrApiUrl;
});
