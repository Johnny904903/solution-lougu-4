import requests
u='https://cdn.luogu.com.cn/problemset-open/latest.ndjson.gz'
try:
    r=requests.get(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','Referer':'https://www.luogu.com.cn/'},timeout=60,stream=True)
    print(r.status_code, r.headers.get('content-type'), r.headers.get('content-length'), r.headers.get('last-modified'))
    if r.status_code==200:
        n=0
        with open('luogu_data/problemset-open.ndjson.gz','wb') as f:
            for chunk in r.iter_content(1024*1024):
                f.write(chunk); n+=len(chunk)
        print('downloaded',n,'bytes')
except Exception as e: print('ERR',type(e).__name__,str(e)[:200])
