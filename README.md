# NanoOrbit — Distributed Big Data Pipeline (Spark 3.5 & HDFS)


## Documentation
- `docs/nanoorbit-synthese.pdf` — Recruteurs / jury : rapport complet de synthèse.
- `docs/architecture.md` — Tech leads : 3 zones HDFS, modèle en étoile SCD2 et ADR courtes.
- `docs/benchmarks.md` — Performance : compactage Parquet, Catalyst, skew et montée en charge.
- `notebooks/BDF_Projet_E1.ipynb` à `E4.ipynb` — Implémentation : exécution reproductible.
- `src/nanoorbit_transforms.py` — Transformations : conversion K -> °C, normalisation d'ID et validation.
- `tests/test_transforms.py` — Tests unitaires : exécution via `python -m unittest discover -s tests -v`.
Pipeline Big Data distribué conçu dans le cadre du module **Big Data Frameworks** (M1 PEX Data Engineering & IA, EFREI Bordeaux — binôme avec Allan Miguel Domguia) pour ingérer, fiabiliser et modéliser les données de **48 nanosatellites** (7 sources hétérogènes) et produire **7 indicateurs quotidiens**.

![Architecture NanoOrbit](assets/architecture-3-zones.png)

## Architecture 3 zones (HDFS)

- **RAW** : stockage brut immuable (réplication HDFS x3) pour garantir le rejeu.
- **CURATED** : nettoyage, dédoublonnage, conversions K -> °C, quarantaine (10 105 anomalies tracées sur P3) et Parquet partitionné par date.
- **ANALYTICS** : modèle en étoile (4 dimensions, 3 faits) avec jointures temporelles sur période de validité (évitant +46,8 % de sur-facturation).

## Résultats clés (palier P3 — 120 jours)

- **Petits fichiers (`events`)** : 34 560 JSON (31,7 s) -> 120 Parquet (1,24 s), gain x25.
- **Élagage Catalyst (santé batterie)** : 45,89 s (193,1 Mo) -> 2,28 s (24,6 Mo), gain x20.
- **Déséquilibre (`NO-01`)** : tâche max réduite de 4,09 s à 2,45 s (-40 %).
- **Montée en charge (P2 -> P3)** : volume x10,0 pour un temps x3,3.
- **Résilience HDFS** : lecture P3 terminée (52,57 s) malgré l'arrêt d'un DataNode.

## Livrables

- [Dossier de synthèse complet](docs/nanoorbit-synthese.pdf)




