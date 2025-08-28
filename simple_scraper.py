import requests
from bs4 import BeautifulSoup

def simple_scraper(url):
    response = requests.get(url)
    if response.status_code != 200:
        print(f'request failed, code: {response.status_code}')
        return
    
    soup = BeautifulSoup(response.text, 'html.parser')
    title = soup.title.string if soup.title else "None"
    print(f'title: {title}\n')  # \n 表示换行
    
    print("website links:")
    # 下面这一行加上了冒号，否则语法不合法
    for a in soup.find_all('a', href=True):
        print(a['href'])

if __name__ == "__main__":
    target_url = "https://example.com"
    simple_scraper(target_url)