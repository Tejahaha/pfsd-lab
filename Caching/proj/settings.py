from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY='lab-secret'
DEBUG=True
ALLOWED_HOSTS=['*']
INSTALLED_APPS=['django.contrib.contenttypes','django.contrib.auth','django.contrib.sessions','django.contrib.messages','app']
MIDDLEWARE=['django.middleware.security.SecurityMiddleware','django.contrib.sessions.middleware.SessionMiddleware','django.middleware.common.CommonMiddleware','django.contrib.messages.middleware.MessageMiddleware']
ROOT_URLCONF='proj.urls'
TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[BASE_DIR/'app'/'templates'],'APP_DIRS':False,'OPTIONS':{'context_processors':['django.template.context_processors.request','django.contrib.messages.context_processors.messages']}}]
DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
SESSION_ENGINE='django.contrib.sessions.backends.db'
CACHES={'default':{'BACKEND':'django.core.cache.backends.locmem.LocMemCache'}}
STATIC_URL='/static/'
DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
