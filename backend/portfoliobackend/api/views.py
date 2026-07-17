from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response

class AboutView(APIView):


    def get(self,request,*args,**kwargs):

        data = {
                "id": 1,
                "full_name": "AKASH",
                "title": "Software Developer & Educator",
                "bio": "A passionate developer and researcher building scalable applications...",
                "email": "akash@gmail.com",
                "github_url": "https://github.com/akash",
                "linkedin_url": "https://linkedin.com/in/akash",
                "resume_download_url": "https://api.yourdomain.com/media/resume.pdf"
                }
        
        return Response(data=data)



class EducationView(APIView):
    def get(self, request, *args, **kwargs):
        data = [
            {
                "id": 1,
                "institution": "University Name",
                "degree": "Academic Degree",
                "start_date": "2018-08-01",
                "end_date": "2022-05-01",
                "grade_or_cgpa": "8.5",
                "description": "Focused on software engineering and data structures."
            }
        ]
        return Response(data=data)


class ProjectsView(APIView):
    def get(self, request, *args, **kwargs):
        data = [
            {
                "id": 1,
                "title": "DietLense",
                "short_description": "AI-powered food recognition and nutritional analysis app.",
                "long_description": "Built using Gemini models to analyze nutritional data from images...",
                "technologies_used": ["Python", "Django", "Google GenAI SDK"],
                "live_url": "https://dietlense.example.com",
                "github_url": "https://github.com/akash/dietlense",
                "image_url": "https://api.yourdomain.com/media/projects/dietlense_cover.jpg",
                "featured": True
            },
            {
                "id": 2,
                "title": "Interview Prep Blog",
                "short_description": "Educational application for programming interviews.",
                "long_description": "A platform for practicing technical interview questions and Python concepts.",
                "technologies_used": ["Python", "Django REST Framework", "JavaScript"],
                "live_url": "https://prep.example.com",
                "github_url": "https://github.com/akash/interview-prep",
                "image_url": "https://api.yourdomain.com/media/projects/prep_cover.jpg",
                "featured": False
            }
        ]
        return Response(data=data)


class SkillsView(APIView):
    def get(self, request, *args, **kwargs):
        data = [
            {
                "id": 1,
                "category": "Backend",
                "name": "Django REST Framework",
                "proficiency_percentage": 90,
                "icon_url": "https://api.yourdomain.com/media/icons/drf.png"
            },
            {
                "id": 2,
                "category": "Languages",
                "name": "Python",
                "proficiency_percentage": 95,
                "icon_url": None
            },
            {
                "id": 3,
                "category": "Frontend",
                "name": "JavaScript",
                "proficiency_percentage": 85,
                "icon_url": "https://api.yourdomain.com/media/icons/js.png"
            }
        ]
        return Response(data=data)


class CertificationsView(APIView):
    def get(self, request, *args, **kwargs):
        data = [
            {
                "id": 1,
                "name": "Advanced Python & Django Specialization",
                "issuing_organization": "Tech Institute",
                "issue_date": "2024-01-15",
                "expiration_date": None,
                "credential_id": "CERT-12345",
                "credential_url": "https://certificates.example.com/12345"
            }
        ]
        return Response(data=data)


