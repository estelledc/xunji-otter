const grid = document.querySelector("#animation-grid");
const error = document.querySelector("#load-error");

fetch("../extras/animations.json")
  .then((response) => {
    if (!response.ok) throw new Error(`manifest HTTP ${response.status}`);
    return response.json();
  })
  .then((manifest) => {
    for (const animation of manifest.animations) {
      const card = document.createElement("article");
      card.className = "card";

      const image = document.createElement("img");
      image.src = `../extras/${animation.gif}`;
      image.alt = `${animation.name}动画，${animation.frameCount}帧`;
      image.loading = "lazy";

      const copy = document.createElement("div");
      copy.className = "card-copy";
      const id = document.createElement("div");
      id.className = "card-id";
      id.textContent = `${animation.id} · ${animation.frameCount} frames`;
      const title = document.createElement("h3");
      title.textContent = animation.name;
      const meaning = document.createElement("p");
      meaning.textContent = animation.meaning;
      copy.append(id, title, meaning);
      card.append(image, copy);
      grid.append(card);
    }
  })
  .catch(() => {
    error.hidden = false;
  });
