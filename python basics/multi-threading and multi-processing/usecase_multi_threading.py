
import threading
import requests
from bs4 import BeautifulSoup


urls = [
    'https://www.langchain.com/',

    'https://docs.langchain.com/oss/python/langchain/overview',

    'https://docs.langchain.com/oss/python/langchain/quickstart'
]

def fetch_url(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    title = soup.title.string if soup.title else 'No title found'
    print(f'Title for {url}: {title}')


threads = []

for url in urls:
    thread = threading.Thread(target=fetch_url, args=(url,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print('All URLs have been processed.')    


















































































