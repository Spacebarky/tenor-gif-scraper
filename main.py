#I swear this gonna break on a random thursday at 3am...
import httpx
from bs4 import BeautifulSoup
from urllib.parse import quote

def search_tenor(q, limit=50):
    if not q.strip():
        return []
    
    url = f"https://tenor.com/search/{quote(q)}-gifs"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    try:
        with httpx.Client(headers=headers, follow_redirects=True, timeout=10.0) as client:
            res = client.get(url)
            res.raise_for_status()
        
        soup = BeautifulSoup(res.text, "html.parser")
        gifs = []
        
        for img in soup.find_all("img"):
            src = img.get("src", "")
            if "media.tenor.com" in src and src not in gifs:
                gifs.append(src)
                if len(gifs) >= limit:
                    break
        return gifs
    except Exception as e:
        print("error:", e)
        return []

while True:
    q = input("search: ").strip()
    if q.lower() in ["exit", "quit"]:
        break
    if not q:
        continue
        
    print("searching...")
    results = search_tenor(q, 50)
    
    if not results:
        print("nothing found")
        continue
        
    batch = 5
    curr = 0
    total = len(results)
    print(f"found {total}")
    
    while curr < total:
        nxt = min(curr + batch, total)
        for i, url in enumerate(results[curr:nxt], curr + 1):
            print(f"{i}: {url}")
            
        curr = nxt
        
        if curr < total:
            more = input("more? ").strip().lower()
            if more not in ["y", "more", "yes"]:
                break
        else:
            print("end of results")