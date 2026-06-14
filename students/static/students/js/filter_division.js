(function($) {
    $(document).ready(function() {
        console.log("✅ filter_division.js loaded");

        $('#id_student_class').on('change', function() {
            var classId = $(this).val();
            console.log("Selected class:", classId);

            if (!classId) {
                $('#id_class_division').html('<option value="">---------</option>');
                return;
            }

            $.ajax({
                url: '/students/get-divisions/',  // ✅ Correct URL
                data: {
                    class_id: classId
                },
                success: function(data) {
                    var divisionSelect = $('#id_class_division');
                    divisionSelect.empty();
                    divisionSelect.append('<option value="">---------</option>');
                    data.forEach(function(item) {
                        divisionSelect.append(
                            $('<option>', { value: item.id, text: item.name })
                        );
                    });

                    console.log("✅ Divisions loaded:", data);
                },
                error: function() {
                    console.error("❌ Error loading divisions");
                }
            });
        });
    });
})(django.jQuery);
