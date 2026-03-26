from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
# Create your models here.
from django.core import validators,mail
from django.utils.translation import gettext_lazy as _
from django.db import models
from django.utils import timezone
import re



from core.models import BaseModelWithSoftDelete

from .manager import UserManager

class User(AbstractBaseUser, PermissionsMixin):
    
    first_name = models.CharField(_('first name'), max_length=30)    
    last_name = models.CharField(_('last name'), max_length=30)    
    email = models.EmailField(_('email address'), max_length=255, unique=True)    
    is_staff = models.BooleanField(_('staff status'), default=False, help_text=_('Designates whether the user can log into this admin site.'))    
    is_active = models.BooleanField(_('active'), default=True, help_text=_('Designates whether this user should be treated as active. Unselect this instead of deleting accounts.'))
    is_superuser = models.BooleanField(default=False)
    
    date_joined = models.DateTimeField(_('date joined'), default=timezone.now)
    is_trusty = models.BooleanField(_('trusty'), default=False, help_text=_('Designates whether this user has confirmed his account.'))

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    class Meta:
        verbose_name = _('user')
        verbose_name_plural = _('users')

    def get_full_name(self) -> str:
        full_name = '%s %s' % (self.first_name, self.last_name)
        return full_name.strip()

    def get_short_name(self) -> str:
        return self.first_name

    def email_user(self, subject: str, message: str, from_email: str = None) -> str:
        mail.send_mail(subject, message, from_email, [self.email])


class UserInformation(BaseModelWithSoftDelete):

    class DocumentType(models.TextChoices):
        CNH = 'CNH', _('Carteira Nacional de Habilitação')
        RG = 'RG', _('Registro Geral')
        CPF = 'CPF', _('Cadastro de Pessoas Físicas')

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    birth_date = models.DateField(null=True, blank=True)
    city = models.ForeignKey('core.City', on_delete=models.CASCADE)
    document_type = models.CharField(max_length=3, choices=DocumentType.choices, null=True, blank=True)
    document_number = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        verbose_name = _('user information')
        verbose_name_plural = _('user information')

    def __str__(self):
        return f"Information for {self.user.get_full_name()}"
