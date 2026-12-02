## Create project 
```sh
mkdir dataproject
cd dataproject
uv init
uv sync

uv add --dev jupyterlab  psycopg2-binary
uv add --dev sqlalchemy pandas numpy matplotlib
```