from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def InsertPageView(request):
    return render(request, 'app/insert.html')


def _normalize_email(email):
    return email.strip().lower()


def _email_taken(email, exclude_pk=None):
    qs = Student.objects.filter(Email__iexact=email)
    if exclude_pk is not None:
        qs = qs.exclude(pk=exclude_pk)
    return qs.exists()


def InsertData(request):
    if request.method != 'POST':
        return redirect('insertpage')

    fname = request.POST['fname'].strip()
    lname = request.POST['lname'].strip()
    email = _normalize_email(request.POST['email'])
    contact = request.POST['contact'].strip()

    if _email_taken(email):
        messages.error(request, 'Email already exists.')
        return render(request, 'app/insert.html', {
            'fname': fname,
            'lname': lname,
            'email': email,
            'contact': contact,
        })

    Student.objects.create(
        FirstName=fname,
        LastName=lname,
        Email=email,
        Contact=contact,
    )
    messages.success(request, 'Record inserted successfully.')
    return redirect('showPage')


def ShowData(request):
    all_data = Student.objects.all()
    return render(request, 'app/show.html', {'key1': all_data})


def EditPage(request, pk):
    get_data = get_object_or_404(Student, id=pk)
    return render(request, 'app/edit.html', {'key2': get_data})


def UpdateData(request, pk):
    if request.method != 'POST':
        return redirect('editPage', pk=pk)

    get_data = get_object_or_404(Student, id=pk)

    fname = request.POST['fname'].strip()
    lname = request.POST['lname'].strip()
    email = _normalize_email(request.POST['email'])
    contact = request.POST['contact'].strip()

    if _email_taken(email, exclude_pk=pk):
        messages.error(request, 'Email already exists.')
        get_data.FirstName = fname
        get_data.LastName = lname
        get_data.Email = email
        get_data.Contact = contact
        return render(request, 'app/edit.html', {'key2': get_data})

    get_data.FirstName = fname
    get_data.LastName = lname
    get_data.Email = email
    get_data.Contact = contact
    get_data.save()
    messages.success(request, 'Record updated successfully.')
    return redirect('showPage')


def DeleteData(request, pk):
    if request.method != 'POST':
        return redirect('showPage')

    get_data = get_object_or_404(Student, id=pk)
    get_data.delete()
    messages.success(request, 'Record deleted successfully.')
    return redirect('showPage')
