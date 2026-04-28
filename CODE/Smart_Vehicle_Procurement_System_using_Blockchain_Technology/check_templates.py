import sys, os
from pathlib import Path
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','Smart_Vehicle_Procurement_System_using_Blockchain_Technology.settings')
import django
django.setup()
from django.conf import settings
print('BASE_DIR:', settings.BASE_DIR)
print('TEMPLATES DIRS:', settings.TEMPLATES[0]['DIRS'])
from pathlib import Path
p = settings.TEMPLATES[0]['DIRS'][0]
print('DIR type:', type(p))
path = Path(p) / 'index.html'
print('index path:', path)
print('exists:', path.exists())
