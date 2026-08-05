echo "BUILD START"
pip install --break-system-packages --target=packages -r requirements.txt
PYTHONPATH=packages python manage.py collectstatic --noinput --clear
echo "BUILD END"
