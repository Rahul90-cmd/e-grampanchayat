from django.contrib import admin
from .models import Citizen
from .models import Notice
from .models import Yojana, RationNotice, Announcement
from .models import Gallery, Grievance, CertificateRequest

admin.site.register(Gallery)
admin.site.register(Grievance)
admin.site.register(CertificateRequest)
admin.site.register(Yojana)
admin.site.register(RationNotice)
admin.site.register(Announcement)
admin.site.register(Notice)
admin.site.register(Citizen)