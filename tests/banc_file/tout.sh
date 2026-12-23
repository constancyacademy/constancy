cd /home/user/constancy
cp /home/user/t/base323.html index.html
python3 tools/patch_file_gps_routes.py index.html
python3 tools/patch_file_soucoupe.py index.html assets/i18n
python3 tools/patch_file_nuit_avion.py index.html
python3 tools/patch_file_bonnets.py index.html
python3 tools/patch_file_voiture_garee.py index.html
python3 tools/patch_file_roulement.py index.html
python3 tools/patch_file_mot_corps.py index.html
python3 tools/patch_file_avis.py index.html assets/i18n
sh /home/user/t/mk.sh index.html t_a.html
