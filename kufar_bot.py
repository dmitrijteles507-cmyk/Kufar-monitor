import urllib.request

url = "https://www.kufar.by/l/kompyuternaya-tehnika?prc=r%3A0%2C25000&sort=lst.d"

request = urllib.request.Request(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
)

try:
    response = urllib.request.urlopen(request, timeout=20)
    html = response.read().decode("utf-8", errors="replace")
    print("Статус:", response.status)
    print("Размер страницы:", len(html))
    print("Заголовок найден:", "<title>" in html)
except Exception as error:
    print("Ошибка доступа:", error)
    raise
