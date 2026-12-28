(() => {
  if (!document.elementsFromPoint) return;

  const { clientWidth, clientHeight } = document.documentElement;
  const samplePoints = [0.1, 0.5, 0.9];
  const visibleImages = Array.from(document.images).filter((image) => {
    const rect = image.getBoundingClientRect();
    const left = Math.max(0, rect.left);
    const top = Math.max(0, rect.top);
    const width = Math.min(clientWidth, rect.right) - left;
    const height = Math.min(clientHeight, rect.bottom) - top;
    if (width <= 0 || height <= 0) return false;

    return samplePoints.some((x) => samplePoints.some((y) =>
      document.elementsFromPoint(left + width * x, top + height * y).includes(image)
    ));
  });

  for (const image of visibleImages) {
    image.fetchPriority = "high";
    if (image.loading === "lazy") image.loading = "eager";
  }
})();
