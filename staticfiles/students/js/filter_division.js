(function($) {
    $(document).ready(function() {
        console.log("📦 filter_division.js loaded");

        const $classField = $('#id_student_class');
        const $divisionField = $('#id_class_division');

        if (!$classField.length || !$divisionField.length) {
            console.warn("⚠️ Required fields not found");
            return;
        }

        console.log("✅ Binding native change to #id_student_class");

        $classField.off('change').on('change', function() {
            const classId = $(this).val();
            console.log("🎯 Native Change Triggered - Class ID:", classId);

            $divisionField.empty().append('<option value="">---------</option>');

            if (classId) {
                $.ajax({
                    url: "/students/get-divisions/",
                    data: { class_id: classId },
                    success: function(data) {
                        console.log("✅ Divisions loaded:", data);
                        data.forEach(function(division) {
                            $divisionField.append($('<option>', {
                                value: division.id,
                                text: division.name
                            }));
                        });
                        $divisionField.trigger('change');
                    },
                    error: function(err) {
                        console.error("❌ Error fetching divisions:", err);
                    }
                });
            }
        });
    });
})(django.jQuery);