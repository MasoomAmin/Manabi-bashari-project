import io
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.generic import View
from django.apps import apps
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import get_object_or_404
import jdatetime
from .forms import EducationStatusForm, EmployeeForm,BirthPlaceForm,EmployeeNationalIDForm,CurrentJobPositionForm,CurrentEducationRecordForm,AddressForm,EducationHistoryForm,EmploymentHistoryForm,ProvinceForm, VillageForm
# Create your views here.
from .forms import DegreeForm,DistrictForm
from .models import Employee,Address,EducationHistory,EmploymentHistory,Degree,Log,Province,District, Village
from django.contrib import messages
from django.contrib.auth.models import User

from docxtpl import DocxTemplate
from docxtpl import DocxTemplate, InlineImage
from docx.shared import Inches
import datetime
from django.conf import settings
import os
from .utils import user_language_pre,provinces




model_names = {
    "BirthPlace": "Birth Place",
    "CurrentEducationRecord": "Current Education Record",
    "CurrentJobPosition": "Current Job Position",
    "EducationHistory": "Education History",
    "EmploymentHistory": "Employment History",
    "Employee": "Employee",
    "Province": "Province",
    "District": "District",
    "Degree": "Degree",
    "Address": "Address",
    'user': 'User',
    "degree":"Degree",
    "province":"Province",
    "district":"District",
    "employee":"Employee",
    "EmployeeNationalID":"Employee National ID",
    "currentjobposition": "Current Job Position",
    "village":"Village",
    "educationstatus":"Education Status"
}

class DashboardView(View):
    def get(self,request):
        degrees = Degree.objects.filter(show=True)
        employees = Employee.objects.all().count()

        return render(request, 'main/softui/dashboard.html',{
            "degrees":degrees,
            "employees":employees,
            "logs":Log.objects.filter(date=datetime.date.today()).order_by('-id')
        })


class EmployeeListView(View):
    def get(self,request):
        form = EmployeeImportForm()
        employees = Employee.objects.all()
        user_language = self.request.user.settings.language
        return render(request, 'main/softui/employee.html',{
            "employees":employees,
            "form":form,
            "employee_fields":user_language_pre["excel_header"][user_language],
            "employee_search_fields":user_language_pre["excel_header"][user_language][:12]
        })


class EmployeeDetailsView(View):

    def get(self,request,id):
        employee = Employee.objects.get(id=id)
        try:
            current_residence = Address.objects.get(employee=employee,type="current")
        except:
            current_residence = None
        try:
            permenant_residence = Address.objects.get(employee=employee,type="permanent")
        except:
            permenant_residence = None
        education_history = EducationHistory.objects.filter(employee=employee)
        employment_history = EmploymentHistory.objects.filter(employee=employee)
        return render(request, "main/softui/employee_details.html",
        {
            "employee":employee
            ,"current_residence":current_residence
            ,"permenant_residence":permenant_residence
            ,"education_history":education_history
            ,"employment_history":employment_history,
            "user":self.request.user
        }
        )
    


    
class AddEmployeeView(View):
    def get(self,request):
        credentials = EmployeeForm()
        current_job_position = CurrentJobPositionForm()
        national_id = EmployeeNationalIDForm()
        birth_place = BirthPlaceForm()
        provinces = Province.objects.all()
        districts = District.objects.all()
        villages = Village.objects.all()
        return render(request, "main/softui/add_employee.html",{
            "credentials":credentials,
            "current_job_position":current_job_position,
            "national_id":national_id,
            "birth_place":birth_place,
            "provinces":provinces,
            "districts":districts,
            "villages":villages
        })
    
    def post(self,request):
        
        credentials = EmployeeForm(request.POST)
        current_job_position = CurrentJobPositionForm(request.POST)
        national_id = EmployeeNationalIDForm(request.POST)
        birth_place = BirthPlaceForm(request.POST)
        provinces = Province.objects.all()
        districts = District.objects.all()
        villages = Village.objects.all()
        if credentials.is_valid() and current_job_position.is_valid() and national_id.is_valid() and birth_place.is_valid():
            object = credentials.save(commit=False)
            object.photo = request.FILES.get('photo')
            object.birth_date = jdatetime.date(*list(map(int,self.request.POST.get("birth_date").split('-')))).togregorian()
            credentials.save()
            
            currrent_job = current_job_position.save(commit=False)
            
            currrent_job.employee = object
            currrent_job.save()
            
            nat_id = national_id.save(commit=False)
            nat_id.employee = object
            nat_id.issue_date = jdatetime.date(*list(map(int,self.request.POST.get("issue_date").split('-')))).togregorian()
            nat_id.save()

            bir_place = birth_place.save(commit=False)
            bir_place.employee = object
            bir_place.save()
            
            messages.add_message(
                request,
                messages.SUCCESS,
                user_language_pre["success_messages"][self.request.user.settings.language]["employee_message"]
            )
            Log.objects.create(
                log_type="add",
                en="Employee Added Successfully",
                ps="کارکونکی ثبت شو",
                fa="کارمند ثبت شد",
                ar="تم اضافة الموظف ",
                user=request.user
            )
            return render(request, "main/softui/employee.html",
            {
                "employees":Employee.objects.all()
            })
        

        else:
                
            print(f'Faild to Add Employee {current_job_position.errors}')
            print(f'Faild to Add Employee {national_id.errors}')
            print(f'Faild to Add Employee {birth_place.errors}')
            
            messages.add_message(
                request,
                messages.ERROR,
                f'Faild to Add Employee {birth_place.errors}'
            )
            return render(request, "main/softui/add_employee.html",{
                "credentials":credentials,
                "current_job_position":current_job_position,
                "national_id":national_id,
                "birth_place":birth_place,
                "provinces":provinces,
                "districts":districts,
            "villages":villages

            })
        



class MyDeleteView(DeleteView):
    template_name = "main/softui/delete.html"


    def get_model(self):
        model_name = self.kwargs.get('model_name')
        model = None
        if model_name == "user":
            model = apps.get_model('auth', 'User')
        else:
            model = apps.get_model('main', model_name)
        return model
    

    def form_valid(self, form):
        model_name = self.kwargs.get('model_name')
        
        if model_name == "user":
            users = User.objects.all().count()
            if users == 1:
                messages.add_message(
                    self.request,
                    messages.ERROR,
                    {user_language_pre["success_messages"][self.request.user.settings.language]["delete_last_user"]}
                )
                return redirect("users-list")
            if self.request.user == self.get_object():
                messages.add_message(
                    self.request,
                    messages.ERROR,
                    {user_language_pre["success_messages"][self.request.user.settings.language]["delete_your_account"]}
                    
                )
                return redirect("users-list")
        Log.objects.create(
            log_type="delete",
            en=user_language_pre["model_names"]["en"][model_name] + " Deleted Successfully",
            ps=user_language_pre["model_names"]["ps"][model_name] + " حذف شو",
            fa=user_language_pre["model_names"]["fa"][model_name] + " حذف شد",
            ar=user_language_pre["model_names"]["ar"][model_name] + " تم الحذف",
            user=self.request.user
        )

        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["model"] = self.kwargs.get('model_name').lower()
        context["user"] = self.request.user
        model_name = self.kwargs.get('model_name')
        if model_name == "province" or model_name == "district" or model_name == "degree" or model_name == "user" or model_name == "educationstatus" or model_name == "village":
            return context
        context["employee"] = Employee.objects.get(id=self.kwargs['redirect_id'])

        return context
    
    def get_object(self):
        model = self.get_model()
        obj = get_object_or_404(model, pk=self.kwargs['pk'])
        return obj
    
    def get_queryset(self):
        return self.get_model().objects.get()
    
    def get_success_url(self):
        model_name = self.kwargs.get('model_name')
        if model_name == "user":
            messages.add_message(
                self.request,
                messages.SUCCESS,
                f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["delete"]}'
            )
            return reverse("users-list")
        if model_name == "EducationHistory" or model_name == "EmploymentHistory":
            messages.add_message(
                self.request,
                messages.SUCCESS,
                f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["delete"]}'
            ) 
            return reverse("employee-details", kwargs={"id":self.kwargs['redirect_id']})
        if model_name == "province" or model_name == "district" or model_name == "degree" or model_name == "educationstatus" or model_name == "village":
            messages.add_message(
            self.request,
            messages.SUCCESS,
            f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["delete"]}'
            )
            return reverse("settings")
        messages.add_message(
            self.request,
            messages.SUCCESS,
            f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["delete"]}'
        )
        return reverse('employees')
    


class EditView(UpdateView):
    template_name = None
    fields = "__all__"
    form_class = None
    def get_model(self):
        model_name = self.kwargs.get('model_name')
        model = apps.get_model('main', model_name)
        return model

    def get_template_names(self):
        return "main/softui/update.html"

    def get_object(self, queryset=None):
        model = self.get_model()
        obj = get_object_or_404(model, pk=self.kwargs['pk'])
        return obj


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        model_name = self.kwargs.get('model_name')
        context['model'] = user_language_pre["model_names"][self.request.user.settings.language][model_name]
        context["model_name"] = model_name
        context["user"] = self.request.user
        context["provinces"] = Province.objects.all()
        context["districts"] = District.objects.all()
        context["villages"] = Village.objects.all()
        context["object"] = self.get_object()
        context["action"] = user_language_pre["action"]["edit"][self.request.user.settings.language]

        if model_name == "province" or model_name == "district" or model_name == "degree" or model_name == "village" or model_name == "educationstatus":
            return context
        context["employee"] = Employee.objects.get(id=self.kwargs['redirect_id'])
        return context
    
    def get_success_url(self):
        model_name = self.kwargs.get('model_name')

        messages.add_message(
            self.request,
            messages.SUCCESS,
                f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["update"]}'
        )
        Log.objects.create(
            log_type="update",
            en=user_language_pre["model_names"]["en"][model_name] + " Updated Successfully",
            fa=user_language_pre["model_names"]["fa"][model_name] + " به روز رسانی شد ",
            ps=user_language_pre["model_names"]["ps"][model_name] + " سمون شو ",
            ar=user_language_pre["model_names"]["ar"][model_name] + " تم التحديث ",
            user=self.request.user
        )
        if model_name == "province" or model_name == "district" or model_name == "degree" or model_name == "village" or model_name == "educationstatus":
            
            return reverse("settings")
        return reverse("employee-details",kwargs={"id":self.kwargs['redirect_id']})

    def form_valid(self, form):
        model_name = self.kwargs["model_name"]

        if model_name.lower() == "employeenationalid":
            form.instance.issue_date = jdatetime.date(*list(map(int,self.request.POST.get("issue_date").split('-')))).togregorian()
        if model_name.lower() == "employmenthistory":
            form.instance.start_date = jdatetime.date(*list(map(int,self.request.POST.get("start_date").split('-')))).togregorian()
            form.instance.end_date = jdatetime.date(*list(map(int,self.request.POST.get("end_date").split('-')))).togregorian()
        if model_name.lower() == "currenteducationrecord":
            form.instance.graduation_date = jdatetime.date(*list(map(int,self.request.POST.get("graduation_date").split('-')))).togregorian()
        if model_name == "currentjobposition":
            form.instance.assigned_date = jdatetime.date(*list(map(int,self.request.POST.get("assgined_date").split('-')))).togregorian()
        if model_name == "employee":
            form.instance.birth_date = jdatetime.date(*list(map(int,self.request.POST.get("birth_date").split('-')))).togregorian()
        


        return super().form_valid(form)
    def get_form_class(self):
        model_name = self.kwargs.get('model_name')
        if model_name.lower() == 'birthplace':
            self.form_class = BirthPlaceForm
        elif model_name.lower() == 'employeenationalid':
            self.form_class = EmployeeNationalIDForm
        elif model_name.lower() == 'currentjobposition':
            self.form_class = CurrentJobPositionForm
        elif model_name.lower() == "currenteducationrecord":
            self.form_class = CurrentEducationRecordForm
        elif model_name.lower() == "employmenthistory":
            self.form_class = EmploymentHistoryForm
        elif model_name.lower() == "educationhistory":
            self.form_class = EducationHistoryForm
        elif model_name.lower() == "province":
            self.form_class = ProvinceForm
        elif model_name.lower() == "district":
            self.form_class = DistrictForm
        elif model_name.lower() == "degree":
            self.form_class = DegreeForm
        elif model_name.lower() == "employee":
            self.form_class = EmployeeForm
        elif model_name.lower() == "village":
            self.form_class = VillageForm
        elif model_name.lower() == "address":
            self.form_class = AddressForm
        elif model_name.lower() == "educationstatus":
            self.form_class = EducationStatusForm
        else:
            raise ValueError(f"Invalid model name {model_name}")
        return self.form_class
    



   
class AddView(CreateView):
    template_name = None
    form_class = None

    def get_model(self):
        model_name = self.kwargs.get('model_name')
        model = apps.get_model('main', model_name)
        return model

    def get_template_names(self):
        return "main/softui/update.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = self.request.user
        model_name = self.kwargs.get("model_name")
        context["model_name"] = model_name
        context["model"] = user_language_pre["model_names"][self.request.user.settings.language][model_name]
        context["action"] = user_language_pre["action"]["add"][self.request.user.settings.language]
        context["provinces"] = Province.objects.all()
        context["districts"] = District.objects.all()
        context["villages"] = Village.objects.all()

        if model_name == "province" or model_name == "district" or model_name == "degree" or model_name == "village" or model_name == "educationstatus":
            return context
        context["employee"] = Employee.objects.get(id=self.kwargs['pk'])
        return context

    def form_valid(self, form):
        object = form.save(commit=False)
        model_name = self.kwargs.get('model_name')

        if model_name.lower() == "employeenationalid":
            form.instance.issue_date = jdatetime.date(*list(map(int,self.request.POST.get("issue_date").split('-')))).togregorian()
        if model_name.lower() == "employmenthistory":
            form.instance.start_date = jdatetime.date(*list(map(int,self.request.POST.get("start_date").split('-')))).togregorian()
            form.instance.end_date = jdatetime.date(*list(map(int,self.request.POST.get("end_date").split('-')))).togregorian()
        if model_name.lower() == "currenteducationrecord":
            form.instance.graduation_date = jdatetime.date(*list(map(int,self.request.POST.get("graduation_date").split('-')))).togregorian()
        if model_name == "currentjobposition":
            form.instance.assigned_date = jdatetime.date(*list(map(int,self.request.POST.get("assgined_date").split('-')))).togregorian()

            
        if  model_name == "province" or model_name == "district" or model_name == "degree" or model_name == "village" or model_name == "educationstatus":
            messages.add_message(
                self.request,
                messages.SUCCESS,
                    f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["add"]}'
            )
            Log.objects.create(
                log_type="add",
                en=user_language_pre["model_names"]["en"][model_name] + " Added Successfully",
                fa=user_language_pre["model_names"]["fa"][model_name] + "افزود شد ",
                ps=user_language_pre["model_names"]["ps"][model_name] + "ثبت شو ",
                ar=user_language_pre["model_names"]["ar"][model_name] + "تم الاضافة ",
                user=self.request.user
            )
            object.save()
            return super().form_valid(form)
        object.employee = Employee.objects.get(id=self.kwargs['pk'])
        object.save()
        messages.add_message(
            self.request,
            messages.SUCCESS,
                f'{user_language_pre["model_names"][self.request.user.settings.language][model_name]} {user_language_pre["success_messages"][self.request.user.settings.language]["add"]}'
        )
        Log.objects.create(
            log_type="add",
            en=user_language_pre["model_names"]["en"][model_name] + "Added Successfully",
            fa=user_language_pre["model_names"]["fa"][model_name] + "افزود شد",
            ps=user_language_pre["model_names"]["ps"][model_name] + "ثبت شو",
            ar=user_language_pre["model_names"]["ar"][model_name] + "تم الاضافة",
            user=self.request.user
        )
        return super().form_valid(form)
    

    def get_form_class(self):
        model_name = self.kwargs.get('model_name')
        if model_name.lower() == 'birthplace':
            self.form_class = BirthPlaceForm
        elif model_name.lower() == 'employeenationalid':
            self.form_class = EmployeeNationalIDForm
        elif model_name.lower() == 'currentjobposition':
            self.form_class = CurrentJobPositionForm
        elif model_name.lower() == "currenteducationrecord":
            self.form_class = CurrentEducationRecordForm
        elif model_name.lower() == "employmenthistory":
            self.form_class = EmploymentHistoryForm
        elif model_name.lower() == "educationhistory":
            self.form_class = EducationHistoryForm
        elif model_name.lower() == "province":
            self.form_class = ProvinceForm
        elif model_name.lower() == "district":
            self.form_class = DistrictForm
        elif model_name.lower() == "degree":
            self.form_class = DegreeForm
        elif model_name.lower() == "village":
            self.form_class = VillageForm
        elif model_name.lower() == "educationstatus":
            self.form_class = EducationStatusForm
        else:
            raise ValueError(f"Invalid model name {model_name}")
        return self.form_class
    
    def get_success_url(self):
        model_name = self.kwargs.get('model_name')
        if model_name == "province" or model_name == "district" or model_name == "degree" or model_name =="village" or model_name == "educationstatus":
            return reverse("settings")
        return reverse("employee-details",kwargs={"id":self.kwargs["pk"]})




class AddAddressView(View):

    def get(self,request,type,id):
        form = AddressForm()
        provinces = Province.objects.all()
        districts = District.objects.all()
        villages = Village.objects.all()
        return render(request,"main/softui/update.html",
                      {
                            "form":form,
                            "employee":Employee.objects.get(id=id),
                            "model":user_language_pre["model_names"][self.request.user.settings.language]["Address"],
                            "provinces":provinces,
                            "districts":districts,
                            "action":user_language_pre["action"]["add"][self.request.user.settings.language],
                            "villages":villages
                      }
        )

    def post(self,request,type,id):
        form = AddressForm(request.POST)
        provinces = Province.objects.all()
        districts = District.objects.all()
        villages = Village.objects.all()

        if form.is_valid():
            object = form.save(commit=False)
            object.employee = Employee.objects.get(id=id)
            object.type = type
            object.save()
            messages.add_message(request,messages.SUCCESS,f'Address {user_language_pre["model_names"][self.request.user.settings.language]["Address"]} {user_language_pre["success_messages"][self.request.user.settings.language]["add"]}')
            Log.objects.create(
                log_type="add",
                en=user_language_pre["model_names"]["en"]["Address"] + " Added Successfully",
                fa=user_language_pre["model_names"]["fa"]["Address"] + "افزود شد ",
                ps=user_language_pre["model_names"]["ps"]["Address"] + " ثبت شو ",
                ar=user_language_pre["model_names"]["ar"]["Address"] + " تم الاضافة ",
                user=self.request.user
            )
            return redirect("employee-details",id=id)
        messages.add_message(request,messages.ERROR,{user_language_pre["success_messages"][self.request.user.settings.language]["address_failure"]})
        return render(request,"main/softui/update.html",{
                "form":form,
                "employee":Employee.objects.get(id=id),
                "model":user_language_pre["model_names"][self.request.user.settings.language]["Address"],

                "provinces":provinces,
                "districts":districts,
                "villages":villages,

                "Action":user_language_pre["action"]["add"][self.request.user.settings.language]
                })    






class GenerateWordView(View):
    def get(self, request, id):

        try:
            template_path = os.path.join(settings.BASE_DIR, "main", "templates", "word", "template.docx")


            employee = Employee.objects.get(id=id)
            try:
                current_location = Address.objects.get(employee=employee,type="current")
                permanent_location = Address.objects.get(employee=employee,type="permanent")
            except:
                current_location = None
                permanent_location = None

    

            # Load template
            doc = DocxTemplate(template_path)
            emp_his = []
            for i in  EmploymentHistory.objects.filter(employee=employee):
                emp_his.append(
                    {
                        "orgnization": i.organization,
                        "job_title": i.job_title,
                        "start_date": i.start_date,
                        "end_date": i.end_date,
                    }
                )
            # Create image object
            image = "none"
            image_path = os.path.join(settings.MEDIA_ROOT, employee.photo.name)
            if employee.photo:
                image = InlineImage(doc, image_path, width=Inches(1.08), height=Inches(1.4))
            
            job_position = ""
            current_bast_qadam = ""
            assigned_date = ""
            degree = ""
            birth_data = ""
            # Optional Credentails:
            try:
                ethnicity = employee.national_id.ethnicity
            except Exception as e:
                ethnicity = ""

            try:
                job_position = employee.current_job_position.job_position
                current_bast_qadam = employee.current_job_position.bast + "-" + employee.current_job_position.qadam
                assigned_date = employee.current_job_position.assigned_date
            except:
                job_position = ""
                current_bast_qadam = ""
                assigned_date = ""
            
            try:
                degree = employee.current_education.degree
            except:
                degree = ""
            
            try:
                birth_data = f"{employee.birth_place.province}-{employee.birth_place.district }-{employee.birth_place.village}- {employee.birth_date}"
            except:
                birth_data = ""


            
            converted = list(map(int, f"{datetime.date.today()}".split("-")))
            jdate = jdatetime.GregorianToJalali(*converted).getJalaliList()
            # Context data
            context = {
                "name": "Masoom Amin",
                "date": "2025-07-22",
                "father_name": employee.father_name,
                "grandfather_name": employee.grandfather_name,
                "ethnicity": ethnicity,
                "birth_date": employee.birth_date or "",
                "current_job_position": job_position,
                "current_location": current_location,
                "permanent_location": permanent_location,
                "phone": employee.phone,
                "email": employee.email,
                "education": degree,
                "assigned_date": assigned_date,
                "birth": birth_data,
                "image": image,
                "current_bast_qadam":current_bast_qadam ,
                "items":["hello","world"],
                "emp_his": emp_his,
                "date":f"{jdate}".lstrip("(").rstrip(")")
            }

            # Render the document
            doc.render(context)

            # Save to in-memory buffer
            from io import BytesIO
            buffer = BytesIO()
            doc.save(buffer)
            buffer.seek(0)

            # Send as file download response
            response = HttpResponse(buffer.read(), content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document')
            response['Content-Disposition'] = 'attachment; filename="detail.docx"'
            return response
        except Address.DoesNotExist:
            messages.add_message(request,messages.ERROR,{user_language_pre["success_messages"][self.request.user.settings.language]["word_failure"]})
            return redirect("employee-details",id=id)


from django.http import HttpResponse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter
from django.views import View
from .models import Employee

from openpyxl.utils import get_column_letter


class ExportExcelEmployeeView(View):
    
    def post(self,request):
        search_fields = {}
        for i in range(((len(request.POST) - 1) // 2)):
            if f"quantity-{i}" in request.POST:
                if request.POST.get(f"quantity-{i}") == "":
                    continue
                search_fields["{}".format(
                    request.POST[f"item-{i}"])] = request.POST[f"quantity-{i}"]
        
        print(search_fields,request.POST.get("gender"))
        if request.POST.get("all-employees"):
            queryset = Employee.objects.all()
        else:
            queryset = Employee.objects.filter(**search_fields)

        print(Employee.objects.filter(gender="female"))
        print(queryset)
        
        
        # Create workbook and worksheet
        wb = Workbook()
        ws = wb.active
        
        headers = []
                
        target_values = []
        user_language = self.request.user.settings.language
        if user_language != "en":
            ws.sheet_view.rightToLeft = True


        for i in request.POST:
            if i == "csrfmiddlewaretoken" or i.startswith("quantity") or i.startswith("item"):
                continue
            for j in user_language_pre["excel_header"][user_language]:
                if j["value"] == i:
                    target_values.append(j)
                    headers.append(j["name"])

        # Define styles
        header_fill = PatternFill(start_color='4F81BD', end_color='4F81BD', fill_type='solid')
        header_font = Font(color='FFFFFF', bold=True)
        header_alignment = Alignment(horizontal='center', vertical='center')
        
        even_row_fill = PatternFill(start_color='DCE6F1', end_color='DCE6F1', fill_type='solid')
        odd_row_fill = PatternFill(start_color='FFFFFF', end_color='FFFFFF', fill_type='solid')
        
        thin_border = Border(left=Side(style='thin'), 
                            right=Side(style='thin'), 
                            top=Side(style='thin'), 
                            bottom=Side(style='thin'))
        
        # Find the last column index
        last_col = len(headers)

        # Convert column number to Excel letter (e.g., 10 -> J)
        last_col_letter = get_column_letter(last_col)

        # Merge dynamically
        ws.merge_cells(f"A1:{last_col_letter}1")
        main_header = ws['A1']
        main_header.value = user_language_pre["excel_header_title"][user_language]
        main_header.font = Font(size=16, bold=True, color='FFFFFF')
        main_header.fill = PatternFill(start_color='1F497D', end_color='1F497D', fill_type='solid')
        main_header.alignment = Alignment(horizontal='center', vertical='center')
        # Add column headers        
        ws.title = user_language_pre["excel_header_title"][user_language]

        ws.append(headers)
        
        for row_num, obj in enumerate(queryset, 3):
            row = []
            for i in target_values:
                if "-" in i["value"]:
                    try:
                        if i["value"].split("-")[1] == "birth" and obj.birth_place:
                            if i["value"].split("-")[0] == "province":
                                row.append(obj.birth_place.province.name)
                                continue
                            if i["value"].split("-")[0] == "district":
                                row.append(obj.birth_place.district.name)
                                continue
                            if i["value"].split("-")[0] == "village":
                                row.append(obj.birth_place.village.name)
                                continue
                            row.append(getattr(obj.birth_place,i["value"].split("-")[0]))
                    except:
                        row.append("None")
                    try:
                        if i["value"].split("-")[1] == "nat" and obj.national_id:
                            row.append(getattr(obj.national_id,i["value"].split("-")[0]))
                    except:
                        row.append("None")
                    try:
                        if i["value"].split("-")[1] == "ce" and obj.current_education:
                            if i["value"].split("-")[0] == "degree":
                                row.append(obj.current_education.degree.name)
                                continue
                            if i["value"].split("-")[0] == "education_status":
                                row.append(obj.current_education.education_status.name)
                                continue
                            row.append(getattr(obj.current_education, i["value"].split("-")[0]))
                    except:
                        row.append("None")
                    try:
                        if i["value"].split("-")[1] == "cj" and obj.current_job_position:
                            row.append(getattr(obj.current_job_position, i["value"].split("-")[0]))
                    except:
                        row.append("None")
                else:
                    if i["value"] == "gender":
                        row.append(user_language_pre["gender"][user_language][obj.gender])
                        continue
                    row.append(getattr(obj,i["value"]))

            ws.append(row)
            
            # Apply styles to data rows
            for col in range(1, len(row) + 1):
                cell = ws.cell(row=row_num, column=col)
                cell.border = thin_border
                cell.fill = even_row_fill if row_num % 2 == 0 else odd_row_fill
                if col in [1, 6, 7, 8]:  # ID, Gender, Email, Phone columns
                    cell.alignment = Alignment(horizontal='center')
        
        # Auto-adjust column widths with some extra space
        for col_idx in range(1, len(headers) + 1):
            max_length = 0
            column_letter = get_column_letter(col_idx)
            
            # Skip merged cells in the first row
            for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=col_idx, max_col=col_idx):
                for cell in row:
                    try:
                        value = str(cell.value) if cell.value else ''
                        if len(value) > max_length:
                            max_length = len(value)
                    except:
                        pass
            
            adjusted_width = (max_length + 4) * 1.1
            ws.column_dimensions[column_letter].width = adjusted_width
        # Freeze the header row
        ws.freeze_panes = 'A3'
        
        # Prepare response
        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename=employees_export.xlsx'
        wb.save(response)
        
        return response
        
        


        
        return HttpResponse("ok")
    

from .forms import EmployeeImportForm
from .resources import EmployeeResource
from tablib import Dataset



def import_employees(request):
    if Employee.objects.all().count() == 0:
        messages.add_message(
            request,
            messages.WARNING,
            {user_language_pre["success_messages"][request.user.settings.language]["no_employees"]},
        )
        return redirect('employees')
    if request.method == 'POST':
        form = EmployeeImportForm(request.POST, request.FILES)
        if form.is_valid():
            try:
                employee_resource = EmployeeResource()
                dataset = Dataset()
                new_employees = request.FILES['file']
                
                # For Excel files
                imported_data = dataset.load(new_employees.read(), format='xlsx')
                
                # Test import first (dry_run)
                result = employee_resource.import_data(dataset, dry_run=True)
                if not result.has_errors():
                    # Actual import
                    employee_resource.import_data(dataset, dry_run=False)
                    messages.success(request, "Employees imported successfully!")
                    return redirect('employees')  
                else:
                    messages.error(request, "There were errors in the import file.")
                    
            except Exception as e:
                messages.error(request, f"Error importing file: {str(e)}")
    else:
        form = EmployeeImportForm()

    return render(request, 'main/softui/update.html',{
        'model': "employee",
        'form': form,
        "user": request.user,
        "action": "Add",
        "employee":Employee.objects.all().first()
    })

class ProvinceView(View):  
    def get(self, request):
        for i in provinces:
            pro,created = Province.objects.get_or_create(name=i["name"])
            for j in i["districts"]:
                District.objects.get_or_create(name=j, province=pro)

        return redirect('settings')
