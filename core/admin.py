from django.contrib import admin
from .models import (
    UserProfile, Doctor, Institute, ActivityRecommendation, 
    UserApproval, CheckIn, Assessment, Badge, 
    Consultation, ChatMessage, GitaVerse, 
    InstituteLeaderboard, RemovalRequest, MentalHealthAlert,
    InstantRecommendation, LoginActivity
)


# ============= INSTITUTE ADMIN =============
@admin.register(Institute)
class InstituteAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'status', 'is_active', 'applied_date')
    list_filter = ('status', 'is_active', 'applied_date')
    search_fields = ('name', 'registration_number', 'code')
    readonly_fields = ('applied_date', 'approved_date')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'registration_number', 'manager')
        }),
        ('Contact Details', {
            'fields': ('address', 'contact_email', 'contact_phone')
        }),
        ('Documents', {
            'fields': ('id_document', 'license_document')
        }),
        ('Status', {
            'fields': ('status', 'is_active', 'applied_date', 'approved_date')
        }),
    )


# ============= USER PROFILE ADMIN =============
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'institute', 'is_approved', 'is_bot_suspected', 'points', 'level')
    list_filter = ('role', 'is_approved', 'is_bot_suspected', 'institute')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('points', 'level', 'current_streak', 'longest_streak')


# ============= DOCTOR ADMIN =============
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user', 'license_number', 'specialization', 'institute', 'status')
    list_filter = ('status', 'institute', 'specialization')
    search_fields = ('user__username', 'license_number')
    readonly_fields = ('applied_date', 'approved_date')


# ============= CHECKIN ADMIN =============
@admin.register(CheckIn)
class CheckInAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'mood', 'energy', 'sleep_quality')
    list_filter = ('date', 'mood')
    search_fields = ('user__username',)
    readonly_fields = ('created_at',)


# ============= ASSESSMENT ADMIN =============
@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'total_score', 'severity')
    list_filter = ('severity', 'date')
    search_fields = ('user__username',)
    readonly_fields = ('date',)


# ============= BADGE ADMIN =============
@admin.register(Badge)
class BadgeAdmin(admin.ModelAdmin):
    list_display = ('user', 'badge_type', 'earned_date', 'claimed')
    list_filter = ('badge_type', 'claimed', 'earned_date')
    search_fields = ('user__username',)


# ============= CONSULTATION ADMIN =============
@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'status', 'urgency', 'requested_date')
    list_filter = ('status', 'urgency', 'requested_date')
    search_fields = ('patient__username', 'doctor__username')


# ============= CHATMESSAGE ADMIN =============
@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'consultation', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('sender__username',)


# ============= USERATPROVAL ADMIN =============
@admin.register(UserApproval)
class UserApprovalAdmin(admin.ModelAdmin):
    list_display = ('user', 'institute', 'status', 'is_bot_suspected', 'requested_date')
    list_filter = ('status', 'is_bot_suspected', 'requested_date')
    search_fields = ('user__username',)


# ============= ACTIVITY RECOMMENDATION ADMIN =============
@admin.register(ActivityRecommendation)
class ActivityRecommendationAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'title', 'completed', 'recommended_date')
    list_filter = ('activity_type', 'completed', 'recommended_date')
    search_fields = ('user__username', 'title')


# ============= GITA VERSE ADMIN =============
@admin.register(GitaVerse)
class GitaVerseAdmin(admin.ModelAdmin):
    list_display = ('verse_number', 'sanskrit')
    search_fields = ('verse_number', 'sanskrit')


# ============= INSTITUTE LEADERBOARD ADMIN =============
@admin.register(InstituteLeaderboard)
class InstituteLeaderboardAdmin(admin.ModelAdmin):
    list_display = ('institute', 'user', 'total_points', 'rank', 'last_updated')
    list_filter = ('institute', 'last_updated')
    search_fields = ('user__username',)


# ============= MENTAL HEALTH ALERT ADMIN =============
@admin.register(MentalHealthAlert)
class MentalHealthAlertAdmin(admin.ModelAdmin):
    list_display = ('user', 'severity', 'doctor_notified', 'institute_notified', 'timestamp')
    list_filter = ('severity', 'doctor_notified', 'institute_notified', 'timestamp')
    search_fields = ('user__username',)


# ============= INSTANT RECOMMENDATION ADMIN =============
@admin.register(InstantRecommendation)
class InstantRecommendationAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity_type', 'title', 'completed', 'created_at')
    list_filter = ('activity_type', 'completed', 'created_at')
    search_fields = ('user__username', 'title')


# ============= REMOVAL REQUEST ADMIN =============
@admin.register(RemovalRequest)
class RemovalRequestAdmin(admin.ModelAdmin):
    list_display = ('entity_type', 'status', 'requested_date', 'requested_by')
    list_filter = ('status', 'entity_type', 'requested_date')
    search_fields = ('requested_by__username',)


# ============= LOGIN ACTIVITY ADMIN =============
@admin.register(LoginActivity)
class LoginActivityAdmin(admin.ModelAdmin):
    list_display = ('user', 'timestamp', 'ip_address')
    list_filter = ('timestamp',)
    search_fields = ('user__username', 'ip_address')
    readonly_fields = ('timestamp',)
