document.addEventListener('DOMContentLoaded', function () {
    const tryDisableSelect2 = () => {
        if (typeof django === 'undefined' || typeof django.jQuery === 'undefined') {
            console.log('⏳ Waiting for django.jQuery...');
            return setTimeout(tryDisableSelect2, 100);
        }

        const $ = django.jQuery;

        // Check if the Select2 plugin is loaded
        if (typeof $.fn.select2 === 'undefined') {
            console.log('⏳ Waiting for Select2 plugin...');
            return setTimeout(tryDisableSelect2, 100);
        }

        // Now safe to destroy select2
        if ($('#id_student_class').hasClass('select2-hidden-accessible')) {
            $('#id_student_class').select2('destroy');
            console.log('❌ Select2 removed from student_class');
        }

        if ($('#id_class_division').hasClass('select2-hidden-accessible')) {
            $('#id_class_division').select2('destroy');
            console.log('❌ Select2 removed from class_division');
        }
    };

    tryDisableSelect2();
});