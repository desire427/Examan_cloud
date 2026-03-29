import json
import joblib
import pandas as pd
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

MODEL_COLUMNS = [
    'surface_m2',
    'qualite',
    'annee_construction',
    'surface_sous_sol',
    'nb_salles_bain',
    'nb_parking',
    'nb_pieces',
    'surface_terrain',
]

# Facteur de conversion m² → sqft (le modèle a été entraîné en sqft)
M2_TO_SQFT = 10.764

model = None
load_error = None

for path in [
    settings.BASE_DIR / 'mon_modele_immobilier.pkl',
    settings.BASE_DIR.parent / 'mon_modele_immobilier.pkl',
]:
    if path.exists():
        try:
            model = joblib.load(path)
            print(f"✅ Modèle chargé : {path}")
            break
        except Exception as e:
            load_error = str(e)
else:
    if model is None and load_error is None:
        load_error = f"Fichier .pkl introuvable dans {settings.BASE_DIR}"
        print(f"❌ {load_error}")


def home(request):
    return render(request, 'index.html')


@csrf_exempt
def predict(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Méthode non autorisée'}, status=405)

    if not model:
        return JsonResponse({'error': load_error or 'Modèle non chargé'}, status=500)

    try:
        data = json.loads(request.body)

        # ── Valeurs saisies en m² par l'utilisateur ────────────
        surface_m2       = float(data['surface_m2'])
        surface_sous_sol = float(data['surface_sous_sol'])
        surface_terrain  = float(data['surface_terrain'])

        features = {
            # Conversion m² → sqft car le modèle a été entraîné sur Ames Housing (sqft)
            'surface_m2'         : surface_m2       * M2_TO_SQFT,
            'qualite'            : int(data['qualite']),
            'annee_construction' : int(data['annee_construction']),
            'surface_sous_sol'   : surface_sous_sol * M2_TO_SQFT,
            'nb_salles_bain'     : int(data['nb_salles_bain']),
            'nb_parking'         : int(data['nb_parking']),
            'nb_pieces'          : int(data['nb_pieces']),
            'surface_terrain'    : surface_terrain  * M2_TO_SQFT,
        }

        df = pd.DataFrame([features])[MODEL_COLUMNS]

        prix_usd = float(model.predict(df)[0])

        # Conversion USD → XOF
        prix_xof = round(prix_usd * 600)

        return JsonResponse({
            'prix_estime' : prix_xof,
            'prix_min'    : round(prix_xof * 0.85),
            'prix_max'    : round(prix_xof * 1.15),
            'confiance'   : 82,
        })

    except KeyError as e:
        return JsonResponse(
            {'error': f'Champ manquant : {e}. Tous les 8 champs sont obligatoires.'},
            status=400
        )
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)