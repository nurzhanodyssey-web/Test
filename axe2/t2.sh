#!/bin/bash
# t2.sh имя cols план:кадр … — быстрый лист проверки в scratchpad/bl/tm/имя.jpg
W=${W:-300} H=${H:-534} SPP=${SPP:-3} exec ./t.sh $1.jpg $2 "${@:3}"
