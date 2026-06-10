import django.db.backends.mysql.base as mysql_base
from django.db.backends.mysql import base

original = base.DatabaseWrapper.data_types

def patch():
    base.DatabaseWrapper.__version_info = (10, 6, 0)

patch()