
// Lấy thông tin hồ sơ từ trình duyệt
const defaultProfile = {
    fullName: "Nguyễn Văn A",
    className: "66HTTT2",
    major: "Hệ thống thông tin",
    interests: "Cơ sở dữ liệu, Lập trình web"
};

let profile = JSON.parse(localStorage.getItem("studentProfile")) || defaultProfile;

// Hiển thị thông tin hồ sơ
function displayProfile() {
    document.getElementById("fullName").textContent = profile.fullName;
    document.getElementById("className").textContent = profile.className;
    document.getElementById("major").textContent = profile.major;
    document.getElementById("interests").textContent = profile.interests;
}

// Mở biểu mẫu chỉnh sửa
function editProfile() {
    document.getElementById("inputName").value = profile.fullName;
    document.getElementById("inputClass").value = profile.className;
    document.getElementById("inputMajor").value = profile.major;
    document.getElementById("inputInterests").value = profile.interests;

    document.getElementById("editForm").style.display = "block";
}

// Lưu thông tin mới
function saveProfile(event) {
    event.preventDefault();

    const fullName = document.getElementById("inputName").value.trim();
    const className = document.getElementById("inputClass").value.trim();
    const major = document.getElementById("inputMajor").value.trim();
    const interests = document.getElementById("inputInterests").value.trim();

    if (!fullName || !className || !major || !interests) {
        alert("Vui lòng nhập đầy đủ thông tin!");
        return;
    }

    profile = { fullName, className, major, interests };

    localStorage.setItem("studentProfile", JSON.stringify(profile));

    displayProfile();

    document.getElementById("editForm").style.display = "none";

    alert("Cập nhật thông tin cá nhân thành công!");
}

// Hiển thị hồ sơ khi mở trang
displayProfile();

function cancelEdit() {
    document.getElementById("editForm").style.display = "none";
}

