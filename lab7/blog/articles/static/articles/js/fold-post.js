var foldBtns = document.getElementsByClassName("fold-button");

for (var i = 0; i < foldBtns.length; i++) {
    foldBtns[i].addEventListener("click", function(event) {
        var btn = event.target;
        var post = btn.parentElement;

        post.classList.toggle("folded");

        if (post.classList.contains("folded")) {
            btn.innerHTML = "развернуть";
        } else {
            btn.innerHTML = "свернуть";
        }
    });
}