$(document).ready(function(){
    console.log("Student Script loaded!");

    $("#studentForm").submit(function (event) {
        event.preventDefault();
        
        const student_id = $("#student_id").val();
        const student_name = $("#student_name").val();
        const student_email = $("#student_email").val();
        const student_age = $("#student_age").val();

        const formData = new FormData(this);
        formData.append("student_id", student_id);
        formData.append("student_name", student_name);
        formData.append("student_email", student_email);
        formData.append("student_age", student_age);
        formData.append("profile_image", $("#profile_image")[0].files[0]);
        formData.append("csrfmiddlewaretoken", $("input[name='csrfmiddlewaretoken']").val());
        

        console.log(`Student Name: ${student_name}, Email: ${student_email}, Age: ${student_age}`);


        $.ajax({
            url: "/student/add/",
            method: "POST",
            data: formData,
            processData: false,
            contentType: false,

            success: function (response) {
                $("#student_name").val("");
                $("#student_email").val("");
                $("#student_age").val("");
                $("#acknowledge").text(response.message)
                    .css("color", "green")
                    .fadeIn().delay(3000).fadeOut();
                $("#uploadedImage").html(
                    `<img src="${response.image}" width="150" height="200">`
                );
                $("#studentList").html(response.students);
            },

            error: function (error) {
                const errMsg = error.responseJSON?.message || "Something went wrong"
                $("#acknowledge").text(error.responseJSON.message)
                    .css("color", "red")
                    .fadeIn().delay(3000).fadeOut();
            }
        });
    });
});