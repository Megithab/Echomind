# echocore/models.py
from django.db import models
from django.contrib.auth import get_user_model
import uuid, hashlib

User = get_user_model()

class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class AnonymousProfile(models.Model):
    id   = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    hash = models.CharField(max_length=64, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return str(self.id)[:8]

class Post(models.Model):
    EMOTION = [('sad','Sad'),('fear','Fear'),('stress','Stress'),
               ('anger','Anger'),('panic','Panic'),('confused','Confused')]
    GENDER  = GENDER = [('M','♂ Male'), ('F','♀ Female')]
    TEMP    = [(1,'1 – cool/factual'),(2,'2'),(3,'3 – balanced'),(4,'4'),(5,'5 – warm/emotional')]

    id           = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    profile      = models.ForeignKey(AnonymousProfile, on_delete=models.CASCADE, related_name='posts')
    category     = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    title        = models.CharField(max_length=120, blank=True)
    body         = models.TextField()
    image        = models.ImageField(upload_to='posts/', blank=True, null=True)
    emotion_tag  = models.CharField(max_length=12, choices=EMOTION)
    intensity    = models.PositiveSmallIntegerField(choices=[(i,i) for i in range(1,6)])
    is_crisis    = models.BooleanField(default=False)
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    # NEW
    temperature  = models.PositiveSmallIntegerField(choices=TEMP, default=3)
    gender       = models.CharField(max_length=1, choices=GENDER, default='N')
    emotion_text = models.CharField(max_length=120, blank=True, help_text="How would you describe this feeling in your own words?")

    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return f"{self.emotion_tag} · {self.created_at.strftime('%d %b')}"

class AIResponse(models.Model):
    post = models.OneToOneField(Post, on_delete=models.CASCADE, related_name='ai_response')
    text = models.TextField()
    safety = models.CharField(max_length=12, choices=[('safe','Safe'),('escalate','Escalate')])
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"AI reply to {self.post.id}"

class Comment(models.Model):
    post    = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    profile = models.ForeignKey(AnonymousProfile, on_delete=models.CASCADE)
    text    = models.TextField(max_length=700)
    parent  = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['created_at']
    def __str__(self):
        return f"comment on {self.post.id}"