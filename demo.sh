eval $(poetry env activate)

poetry run bsm_option_pricer -s 25966.40 -k 25950.00 -v 0.06 -r 0.07 -t 3 -o CALL -c 50 
poetry run bsm_option_pricer -s 980.30 -k 975.00 -v 0.15 -r 0.07 -t 30 -o CALL -c 5 
