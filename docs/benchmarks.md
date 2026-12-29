# Benchmarks & Résilience — NanoOrbit

| Axe | Observation / Résultat |
| :--- | :--- |
| Compactage | 34 560 JSON -> 120 Parquet (gain de lecture x25) |
| Elagage Catalyst | PartitionFilters / ReadSchema (jusqu'a x20 sur sante batterie) |
| Skew / Desequilibre | Satellite NO-01 : -40 % sur la tache la plus longue |
| Modelisation temporelle | SCD Type 2 : evite une sur-facturation de +46,8 % |
| Qualite / Quarantaine | 10 105 lignes isolees et tracees |
| Montee en charge | P2 -> P3 (volume x10, temps x3,3) |
| Tolerance aux pannes | Replication HDFS x3 (resilience a la perte d'un DataNode) |

## Commandes de verification rapides
- `git status -s`
- `Get-ChildItem docs, notebooks, assets`

## Interprétation & limites
- **Gain d'échelle sous-linéaire** : passer du palier P2 au palier P3 multiplie le volume par 10 pour un temps ×3,3 grâce au compactage Parquet et à l'élagage Catalyst.
- **Limites du périmètre** : les benchmarks ont été mesurés dans l'environnement de labo EFREI ; l'orchestration automatisée (type Airflow/CI) et le déploiement multi-nœuds hors Docker restent hors périmètre.
