"""Contrôle le flux ChatGPT de Pickle Master avant de le publier.

Usage : python -I verifier_flux.py <flux.csv> [--min 200]
Sort en code 0 si le flux est publiable, 1 sinon (motif sur la sortie d'erreur).
Le flux vient de https://picklemaster.fr/collections/all?view=chatgpt (gabarit collection.chatgpt du thème).
"""
import csv, json, re, sys

ENTETE = ("item_id,title,description,url,brand,seller_name,seller_url,image_url,additional_image_urls,"
          "availability,condition,price,sale_price,target_countries,shipping_price,accepts_returns,"
          "return_deadline_in_days,return_policy,is_eligible_search,group_id,listing_has_variations,variant_dict").split(",")
PRIX = re.compile(r"^\d+\.\d{2} EUR$")


def echec(motif):
    print("REFUS : " + motif, file=sys.stderr)
    sys.exit(1)


def main():
    chemin = sys.argv[1]
    mini = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 200
    brut = open(chemin, "rb").read()
    try:
        texte = brut.decode("utf-8")
    except UnicodeDecodeError:
        echec("pas en UTF-8")
    if texte.lstrip().startswith("<"):
        echec("page HTML reçue au lieu du CSV")
    lignes = list(csv.reader(texte.splitlines()))
    if not lignes or lignes[0] != ENTETE:
        echec("en-tête inattendu : %r" % (lignes[0] if lignes else None))
    rangs = [dict(zip(ENTETE, l)) for l in lignes[1:] if l]
    if len(rangs) < mini:
        echec("%d produits seulement (minimum %d)" % (len(rangs), mini))
    vus = set()
    for i, l in enumerate(lignes[1:], 2):
        if l and len(l) != len(ENTETE):
            echec("ligne %d : %d colonnes au lieu de %d" % (i, len(l), len(ENTETE)))
    for r in rangs:
        k = r["item_id"]
        if not re.fullmatch(r"PM-\d+", k):
            echec("identifiant invalide %r" % k)
        if k in vus:
            echec("identifiant en double %s" % k)
        vus.add(k)
        for champ in ("title", "description", "url", "brand", "image_url"):
            if not r[champ].strip():
                echec("%s : %s vide" % (k, champ))
        if not r["url"].startswith("https://picklemaster.fr/products/"):
            echec("%s : url %r" % (k, r["url"]))
        if not PRIX.match(r["price"]) or (r["sale_price"] and not PRIX.match(r["sale_price"])):
            echec("%s : prix %r / %r" % (k, r["price"], r["sale_price"]))
        if r["availability"] not in ("in_stock", "out_of_stock"):
            echec("%s : disponibilité %r" % (k, r["availability"]))
        if r["variant_dict"]:
            json.loads(r["variant_dict"])
        if json.loads(r["target_countries"]) != ["FR"]:
            echec("%s : pays %r" % (k, r["target_countries"]))
    dispo = sum(r["availability"] == "in_stock" for r in rangs)
    print("OK : %d produits, %d en stock, %d octets" % (len(rangs), dispo, len(brut)))


main()
