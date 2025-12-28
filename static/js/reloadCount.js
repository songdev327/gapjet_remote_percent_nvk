window.onload = function() {
      const label = document.getElementById("countupLabel");
      let count = 300;

      function updateCountup() {
        label.innerText = count;
        count--;
        if (count >= 0) {
          setTimeout(updateCountup, 1000); // 1秒ごとに更新
        } else {
          label.innerText = "0";
        }
      }

      updateCountup();
    };