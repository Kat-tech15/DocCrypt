from django.db import models
from users.models import CustomUser


class AuditLog(models.Model):

    class Action(models.TextChoices):
        REGISTER = "REGISTER", "Register"
        LOGIN = "LOGIN", "Login"
        LOGOUT = "LOGOUT", "Logout"
        
        CREATE = "CREATE", "Create"
        UPDATE = "UPDATE", "Update"
        DELETE = "DELETE", "Delete"

        UPLOAD = "UPLOAD", "Upload"
        DOWNLOAD = "DOWNLOAD", "Download"
        PREVIEW = "PREVIEW", "Preview"

        PASSWORD_CHANGE = "PASSWORD_CHANGE", "Password"
        PASSWORD_RESET = "PASSWORD_RESET", "Password"

        ACCOUNT_ACTIVATED = "ACCOUNT_ACTIVATED", "Activate"
        ACCOUNT_EDITED = "ACCOUNT_EDITED", "Edit"
        ACCOUNT_DEACTIVATED = "ACCOUNT_DEACTIVATED", "Deactivate"

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, null=True, blank=True, related_name="audit_logs")
    action = models.CharField(max_length=50, choices=Action.choices)
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} - {self.action}"