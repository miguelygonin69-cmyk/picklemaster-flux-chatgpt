# Flux de produits Pickle Master pour ChatGPT

Copie quotidienne du catalogue de [picklemaster.fr](https://picklemaster.fr) au format des flux de produits d'OpenAI (CSV, une ligne par variante).

- Source : le gabarit `collection.chatgpt` du thème, servi à `https://picklemaster.fr/collections/all?view=chatgpt`.
- Chaque jour à 4 h 17 UTC, la tâche `Flux ChatGPT` lit cette page, la contrôle avec `verifier_flux.py` (en-tête, au moins 200 produits, identifiants, prix, stock, pays) et ne publie que si le contrôle passe. En cas d'échec, l'ancien flux reste en ligne et GitHub prévient par courriel.
- Adresse lue par ChatGPT : `https://miguelygonin69-cmyk.github.io/picklemaster-flux-chatgpt/flux-chatgpt.csv`.
- `derniere-verification.txt` porte la date du dernier passage réussi.

Ne pas renommer `flux-chatgpt.csv` : ChatGPT relit cette adresse.
