from urllib.parse import urlparse,urljoin
from bs4 import BeautifulSoup
def normalize_url(url):
    if "://" not in url:
        url = "https://" + url
    u = urlparse(url)
    path = u.path.rstrip("/")   
    path = path.replace("//", "/") 
    
    return f"{u.netloc}{path}"
def get_h1_from_html(html):
    soup = BeautifulSoup(html, "html.parser")
    h1 = soup.find("h1")

    if h1 is None:
        return ""

    return h1.get_text(strip=True)
def get_first_paragraph_from_html(html):
    soup = BeautifulSoup(html, "html.parser")
    p = soup.find("p")

    if p is None:
        return ""

    return p.get_text(strip=True)
def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for a in soup.find_all("a"):
        href = a.get("href")
        if href is None:
            continue
        urls.append(urljoin(base_url, href))
    return urls
def get_images_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    images = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src is None:
            continue
        images.append(urljoin(base_url, src))
    return images
def extract_page_data(html, page_url):
    return {
        "url":page_url, 
        "h1":get_h1_from_html(html), 
        "first_paragraph":get_first_paragraph_from_html(html), 
        "outgoing_links":get_urls_from_html(html,page_url), 
        "image_urls":get_images_from_html(html,page_url)
    }
    normalize_url("https://blog.boot.dev/path")
