const grid = document.querySelector("#animation-grid");
const error = document.querySelector("#load-error");

fetch("assets/animations.json")
  .then((response) => {
    if (!response.ok) throw new Error(`manifest HTTP ${response.status}`);
    return response.json();
  })
  .then((manifest) => {
    grid.replaceChildren();
    for (const animation of manifest.animations) {
      const card = document.createElement("article");
      card.className = "otter-motion";

      const image = document.createElement("img");
      image.src = `assets/${animation.gif}`;
      image.alt = `${animation.name}动画，${animation.frameCount}帧`;
      image.loading = "lazy";
      image.decoding = "async";
      image.width = 576;
      image.height = 360;

      const copy = document.createElement("div");
      copy.className = "otter-motion__copy";
      const id = document.createElement("div");
      id.className = "otter-motion__id";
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
    grid.querySelector(".otter-loading")?.remove();
    error.hidden = false;
  });
