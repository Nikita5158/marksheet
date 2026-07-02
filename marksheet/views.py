from django.shortcuts import render

# Create your views here.
def s_marks(request):
    if request.method=="POST":
        print(request.POST)
        ID=request.POST.get("ID")
        Name=request.POST.get("Name")
        Student_class=request.POST.get("Class")
        Python=int(request.POST.get("Python",0))
        Java=int(request.POST.get("Java",0))
        OPPs=int(request.POST.get("OPPs",0))
        Data_Sci=int(request.POST.get("Data_Sci",0))
        Data_Analytics=int(request.POST.get("Data_Analytics",0))
        total=Python+Java+OPPs+Data_Sci+Data_Analytics
        percent=total/5
        if percent>=95:
            print("A grade")
        elif percent<95 and percent>=80:
            print("B grade")
        elif percent <80 and percent>=65:
            print("C grade")
        elif percent <65 and percent>=35:
            print("D grade")
        else:
            print("Fail")

        data={
            "Id":ID,
            "Name":Name,
            "Class":Student_class,
            "Python":Python,
            "Java":Java,
            "OPPs":OPPs,
            "Data_sci":Data_Sci,
            "Data_Analytics":Data_Analytics,
            "total":total,
            "percent":percent,
        }

        return render(request,"view_marksheet.html",data)
    return render(request,"marksheet.html")


    


