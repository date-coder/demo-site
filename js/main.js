/* =====================================================================
   デイズ不動産 — 共通スクリプト（最小限）
   1) スマホ用ナビ開閉
   2) フォームの必須項目バリデーション（フロント側のみ）
   ※ 実際の送信処理は未設定。各フォームの data-form 属性参照箇所に
      送信先（フォームサービス等）を後で設定してください。
   ===================================================================== */
(function () {
  "use strict";

  /* ---- スマホナビ開閉 ---- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () { nav.classList.remove("is-open"); });
    });
  }

  /* ---- フォームバリデーション ---- */
  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var valid = true;

      // 必須テキスト/メール/電話/セレクト/テキストエリア
      form.querySelectorAll("[required]").forEach(function (field) {
        var row = field.closest(".form__row") || field.parentElement;
        var ok = true;

        if (field.type === "radio") {
          // ラジオはname単位で1つ以上チェック
          var checked = form.querySelector('input[name="' + field.name + '"]:checked');
          ok = !!checked;
        } else if (field.type === "email") {
          ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(field.value.trim());
        } else if (field.type === "checkbox") {
          ok = field.checked;
        } else {
          ok = field.value.trim() !== "";
        }

        if (!ok) { valid = false; if (row) row.classList.add("has-error"); }
        else if (row) { row.classList.remove("has-error"); }
      });

      if (!valid) {
        var firstError = form.querySelector(".has-error");
        if (firstError) firstError.scrollIntoView({ behavior: "smooth", block: "center" });
        return;
      }

      /* ============================================================
         送信処理：
         <!-- 送信先（フォームサービス等）を後で設定 -->
         例) form.action にエンドポイントを設定し form.submit() する、
             もしくは fetch() でPOSTする。
         現状はデモとして成功メッセージのみ表示します。
         ============================================================ */
      var success = form.querySelector(".form-success");
      if (success) {
        success.style.display = "block";
        success.scrollIntoView({ behavior: "smooth", block: "center" });
      }
      form.reset();
    });

    // 入力時にエラー表示を解除
    form.querySelectorAll("input, select, textarea").forEach(function (field) {
      field.addEventListener("input", function () {
        var row = field.closest(".form__row");
        if (row) row.classList.remove("has-error");
      });
    });
  });

  /* ---- 現在の年をフッターに反映 ---- */
  var y = document.getElementById("js-year");
  if (y) y.textContent = new Date().getFullYear();
})();
