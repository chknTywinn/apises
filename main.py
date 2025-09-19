import requests

url = "https://restcountries.com/v3.1/all?fields=name"
odgovor = requests.get(url)
drzave = odgovor.json()
dr=[]

#preberemo vse države iz all linka v seznam
for d in drzave[:5]:
    dr.append(d.get("name").get("official"))
#print(dr)

#vsako državo iz seznama pokličemo na endpoint z detajli države
"""for d in dr:
    c = requests.get(f"https://restcountries.com/v3.1/name/{d}").json()
    print(c[0].get("capital"))
    #[0]["capital"][0]"""

md=""
m=0
for d in dr:
    c = requests.get(f"https://restcountries.com/v3.1/name/{d}").json()
    
    #print(c[0].get("borders"))
    #if len(c[0].get("borders"))>m:
        #m=len(c[0].get("borders"))
        #md=d
print(m,md)
    #$[0]["borders"][0]
    
