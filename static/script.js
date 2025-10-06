async function sendMessage() {
    const msg=document.getElementById("message").value;
    const mode = document.getElementById("mode").value;
    const chat=document.getElementById("chat")

    const l1=document.createElement("label");
    const l2=document.createElement("label");
    l1.innerText="you";
    l1.className="l1";
    l2.innerText="bot";
    l2.className="l2";

    const p = document.createElement("p");
    p.className = "user-message";
    p.innerText = `${msg}`;
    chat.appendChild(l1);
    chat.appendChild(p);

    const res = await fetch("/", {
        method: "POST",
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ message: msg, user_id: "user123", mode: mode })
      });
    const data = await res.json();
    const p1=document.createElement("p")
    p1.className = "bot-message";
    p1.innerText = `${data.response}`;
    chat.appendChild(l2);
    chat.appendChild(p1);
}