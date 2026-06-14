(function waitForSelect2Destroy() {
    // Wait for global jQuery (Jet loads it later)
    if (typeof window.jQuery === 'undefined') {
        console.log('⏳ Waiting for jQuery...');
        return setTimeout(waitForSelect2Destroy, 100);
    }

    const $ = window.jQuery;

    if (typeof $.fn.select2 === 'undefined') {
        console.log('⏳ Waiting for Select2 plugin...');
        return setTimeout(waitForSelect2Destroy, 100);
    }

    const $classSelect = $('#id_student_class');
    const $divisionSelect = $('#id_class_division');

    if ($classSelect.hasClass('select2-hidden-accessible')) {
        $classSelect.select2('destroy');
        console.log('❌ Select2 removed from student_class');
    }

    if ($divisionSelect.hasClass('select2-hidden-accessible')) {
        $divisionSelect.select2('destroy');
        console.log('❌ Select2 removed from class_division');
    }
})();