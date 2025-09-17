from django.db.transaction import commit
from django.shortcuts import render,redirect, get_object_or_404
from django.views import View
from property.forms import SignupForm,LoginForm,SupportForm
from django.core.mail import send_mail
from property.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required,user_passes_test
from django.utils.decorators import method_decorator
from property.models import Category,Property
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator



class HomeView(View):
    def get(self,request):
        return render(request,'home.html')


@method_decorator(login_required,name='dispatch')
class MainHomeView(View):
    def get(self,request):
        return render(request,'mainhome.html')



class SignupView(View):
    def get(self,request):
        form_instance=SignupForm()
        return render(request,'signup.html',{'form':form_instance})
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            user=form_instance.save(commit=False)
            user.is_active=False
            user.save()
            user.generate_otp()
            send_mail(
                "Verification OTP from PropVista",
                user.otp,
                "brinetlouis@gamil.com",
                [user.email],
                fail_silently=False,
            )
            return redirect("property:otp")



class OtpView(View):
    def get(self,request):
        return render(request, 'otp.html', )
    def post(self,request):
        otp=request.POST['otp']
        try:
            u=User.objects.get(otp=otp)
            u.is_active=True
            u.is_verified=True
            u.save()
            return redirect('property:home')
        except:
            messages.error(request,"Invalid OTP")
            return redirect('property:otp')



class LoginView(View):
    def get(self,request):
        form_instance=LoginForm()
        return render(request,'login.html',{'form':form_instance})
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            name=form_instance.cleaned_data['username']
            pwd = form_instance.cleaned_data['password']
            user=authenticate(username=name,password=pwd)
            if user and user.is_superuser==True:
                login(request,user)
                return redirect('property:category')
            elif user and user.is_superuser==False:
                login(request, user)
                return redirect('property:category')

            else:
                print("invalid user credentials")
                return redirect('property:signin')



@method_decorator(login_required,name='dispatch')
class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect('property:home')


from django.views.generic import ListView, CreateView, UpdateView

@method_decorator(login_required,name='dispatch')
class CategoryView(ListView):
    model = Category
    template_name = 'mainhome.html'
    context_object_name = 'cate'



from django.forms import modelformset_factory
from django.urls import reverse_lazy
from property.models import Property, PropertyImage,ContactSeller
from property.forms import AddPropertyForm, PropertyImageForm,ContactSellerForm

@method_decorator(login_required,name='dispatch')
class AddPropertyView(View):
    template_name = 'addproperty.html'
    success_url = reverse_lazy('property:category')  # change as needed

    def get(self, request):
        property_form = AddPropertyForm()
        ImageFormSet = modelformset_factory(PropertyImage, form=PropertyImageForm, extra=4)
        image_formset = ImageFormSet(queryset=PropertyImage.objects.none())
        return render(request, self.template_name, {
            'form': property_form,
            'formset': image_formset
        })

    def post(self, request):
        property_form = AddPropertyForm(request.POST)
        ImageFormSet = modelformset_factory(PropertyImage, form=PropertyImageForm, extra=4)
        image_formset = ImageFormSet(request.POST, request.FILES, queryset=PropertyImage.objects.none())

        if property_form.is_valid() and image_formset.is_valid():
            property_obj = property_form.save(commit=False)
            property_obj.user=request.user
            property_obj.save()
            for form in image_formset.cleaned_data:
                if form:
                    PropertyImage.objects.create(property=property_obj, image=form['image'])
            return redirect(self.success_url)

        return render(request, self.template_name, {
            'form': property_form,
            'formset': image_formset
        })


@method_decorator(login_required,name='dispatch')
class PropertyView(View):
    def get(self,request,i):
        c=Category.objects.get(id=i)
        return render(request,'properties.html',{'cate':c} )


@method_decorator(login_required,name='dispatch')
class ViewProperty(View):
    def get(self,request,i):
        p=Property.objects.get(id=i)
        return  render(request,'viewproperty.html',{'pro':p})

@method_decorator(login_required,name='dispatch')
class ContactSellerView(View):
    def get(self,request,i):
        form_instance=ContactSellerForm()
        return render(request,'seller.html',{'form':form_instance})
    def post(self,request,i):
        form_instance=ContactSellerForm(request.POST)
        property_obj = get_object_or_404(Property, id=i)
        if form_instance.is_valid():
            u=form_instance.save(commit=False)
            u.property=property_obj
            u.save()
            return redirect('property:category')

@method_decorator(login_required,name='dispatch')
class MyListingsView(View):
    def get(self,request):
        obj=Property.objects.filter(user=request.user)
        return render(request,'mylistings.html',{'pro':obj})


@method_decorator(login_required,name='dispatch')
class EditPropertyView(UpdateView):
    form_class = AddPropertyForm
    template_name = 'edit.html'
    model = Property
    success_url = reverse_lazy('property:mylistings')


@method_decorator(login_required,name='dispatch')
class DeletePropertyView(View):
    def get(self,request,i):
        p=Property.objects.get(id=i)
        p.delete()
        return redirect('property:mylistings')


@method_decorator(login_required,name='dispatch')
class InboxView(View):
    def get(self,request,i):
        pro_obj=get_object_or_404(Property,id=i)
        messages=ContactSeller.objects.filter(property=pro_obj)
        return render(request,'inbox.html',{'message':messages})


@method_decorator(login_required,name='dispatch')
class MessageView(View):
    def get(self,request,i):
        messages=ContactSeller.objects.filter(id=i)
        return render(request,'message.html',{'message':messages})

from django.db.models import Q
@method_decorator(login_required,name='dispatch')
class SearchView(View):

    def get(self,request):
        data=request.GET.get('k')
        print(data)
        p=Property.objects.filter(Q(name__icontains=data) | Q(location__icontains=data))
        return render(request,'search.html',{'pro':p})



class SupportView(View):
    def get(self,request):
        form_instance=SupportForm()
        return render(request,'support.html',{'form':form_instance})
    def post(self,request):
        form_instance=SupportForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('property:category')