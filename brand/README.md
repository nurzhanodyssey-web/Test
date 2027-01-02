# Channel pictures

| File | What it is | Size |
|---|---|---|
| `out/avatar.png` | channel picture (shown as a circle) | 800x800 |
| `out/banner_1.jpg` | banner 1: the words climb the green steps, the hero runs up | 2560x1440 |
| `out/banner_2.jpg` | banner 2: wall of real photos from the episodes | 2560x1440 |
| `out/watermark.png` | small picture over the videos, transparent background | 150x150 |
| `out/watermark_big.png` | the same sticker, large | 600x600 |

Everything important in the banners stands inside the middle 1546x423 px, the part that every device shows.

Build: `python3 brand/lens.py`, `python3 brand/render.py face brand/src/face.png 32 75 hood`, `python3 brand/render.py peek brand/src/peek.png 32 75`, `python3 brand/render.py banner brand/src/banner.png 32 100`, then `python3 brand/make.py`.

## Куда загружать (YouTube Studio)

Настройка канала → раздел с фото, баннером и водяным знаком:
1. Фото профиля: `avatar.png`
2. Баннер: `banner_1.jpg` или `banner_2.jpg`
3. Водяной знак: `watermark.png`, время показа «Весь ролик»

## Credits: paste into the channel description

For banner 1:
```
Banner photos (cropped, recolored and combined):
• "Lightning storm off Cooke Point, Port Hedland, Australia" by Jim Wang, CC BY 2.0, flickr.com/photos/drwang86/14410410183
• "264 Lightning strike on Sears tower" by Ben Townsend, CC BY 2.0, flickr.com/photos/bwtownsend/4887134484
• "Eiffel Tower, Paris 18 June 2011" by Gervacio Rosales, CC BY 3.0, Wikimedia Commons
```

For banner 2:
```
Banner photos (cropped, recolored, combined; some are illustrations, not the actual objects or places).
Flickr, CC BY 2.0 (creativecommons.org/licenses/by/2.0): stahlmandesign, Prayitno, angeladellatorre, Norlando Pobre, Pictures of Money, Thomas Quine, David Jones, Michael Pereckas, NRDC pix, Ben Townsend, IH, Colin Delaney, Ironchefbalara, Victor (v1ctor), John Lambert Pearson, daddyboskeazy.
Eiffel Tower: gnuckx, CC BY 3.0. Skull: Wellcome Collection, CC BY 4.0.
```

All photos of banner 2 with their links:

| Photo | Author | Link |
|---|---|---|
| Ferris wheel in Pripyat | stahlmandesign | https://www.flickr.com/photos/stahlmandesign/457487760 |
| More Diamond Necklace | Prayitno | https://www.flickr.com/photos/prayitnophotography/8126361958 |
| cristinalyn's four leaf clover. | angeladellatorre | https://www.flickr.com/photos/57593460@N05/5774349822 |
| Hard Disk Drive | Norlando Pobre | https://www.flickr.com/photos/npobre/2595135313 |
| Pile of Cash, Sir? | Pictures of Money | https://www.flickr.com/photos/pictures-of-money/16633914853 |
| Prow of the Vasa | Thomas Quine | https://www.flickr.com/photos/quinet/12774565483 |
| The Sceptre, Orb and Imperial Crown of Austria | David Jones | https://www.flickr.com/photos/davidcjones/6363247509 |
| Broken Toilet Seat (recolored to gold) | Michael Pereckas | https://www.flickr.com/photos/beigephotos/2415281070 |
| Deepwater Horizon fire | NRDC pix | https://www.flickr.com/photos/nrdcpix/8657273401 |
| 264 Lightning strike on Sears tower | Ben Townsend | https://www.flickr.com/photos/bwtownsend/4887134484 |
| Gold coins, Sutton Hoo | IH | https://www.flickr.com/photos/9289838@N06/3314478192 |
| Heavy machinery at the Robin Hood Bay landfill | Colin Delaney | https://www.flickr.com/photos/colind13/5178193721 |
| auh gold bar | Ironchefbalara | https://www.flickr.com/photos/ironchefbalara/4103743132 |
| #computer #online ... #enter | Victor | https://www.flickr.com/photos/v1ctor/16237515382 |
| triple sevens at triple diamonds | John Lambert Pearson | https://www.flickr.com/photos/orphanjones/2369741985 |
| diamonds r us | daddyboskeazy | https://www.flickr.com/photos/85059977@N04/15815237695 |

## EVERMOST set

`evermost/`: name, logo, avatar, banner, video sign, texts. Build: `python3 brand/evermost.py [logo avatar banner]`. Letters: Archivo Expanded (SIL Open Font License).

## ZERO TO CRAZY set

`zerotocrazy/`: name, logo, two avatars, banner, video sign, texts. Build: `python3 brand/zerotocrazy.py [logo avatar avatar2 watermark banner]`. Letters: Luckiest Guy (Apache License 2.0).

## owen billions set

`owenbillions/`: name, two logos, avatar, banner, video sign, phone preview, texts. Build: `python3 brand/owen.py [logo avatar watermark banner preview]`. Needs the cut-out `brand/src/marsyas_cut.png` (not in git; photo by Rodney, CC BY 2.0, flickr.com/photos/rjhuttondfw/1253780899). Letters: Inter (OFL).
