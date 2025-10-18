import requests
from bs4 import BeautifulSoup
import database_films as db



for i in range(1,21):
    req = requests.get(f"https://seriesgraph.com/all-shows/{i}")
    # print(req.text)
    soup = BeautifulSoup(req.text, 'html.parser')
    names = soup.find_all('p', class_="rt-Text rt-r-size-3")
    urls = soup.find_all('a', class_="ShowCard_show-card__Z4e2z")
    imgs = soup.select("div > img")
    for name, url, img in zip(names, urls, imgs):
        req2 = requests.get(f"https://seriesgraph.com/{url.get('href')}")
        soup2 = BeautifulSoup(req2.text, 'html.parser')
        if soup2.select_one("strong.rt-Strong") is not None:
            rating = soup2.select_one("strong.rt-Strong").text
        else: rating = 'None'


        print(rating)
        with db.Session() as sess:
            new_series = db.Series(name=name.text,url=f'https://seriesgraph.com/{url.get('href')}', rating=rating, img=f"https://seriesgraph.com/{img.get("srcset").split()[14]}")
            sess.add(new_series)
            sess.commit()
            print(f'name: {name.text}\nimg: {"https://seriesgraph.com/" + img.get('srcset')}\n{"-"*10}\n')
