import type {
  Animation,
  RetrievedImage,
  WebImage,
} from "../types/knowledge";


interface MediaPanelProps {
  pdfImages: RetrievedImage[];
  webImages: WebImage[];
  animations: Animation[];
  isLoading: boolean;
}


const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL
);


export function MediaPanel({
  pdfImages,
  webImages,
  animations,
  isLoading,
}: MediaPanelProps) {
  return (
    <aside>
      <h3>
        Learning Media
      </h3>

      {isLoading && (
        <p>
          Retrieving media...
        </p>
      )}

      {pdfImages.length > 0 && (
        <section>
          <h4>
            PDF Images
          </h4>

          {pdfImages.map(
            (image) => {
              const imageUrl = (
                `${API_BASE_URL}${image.image_url}`
              );

              return (
                <figure
                  key={
                    `${image.document_id}-${image.page_number}-${image.image_index}`
                  }
                >
                  <img
                    src={imageUrl}
                    alt={
                      `Image from ${image.filename}`
                    }
                  />

                  <figcaption>
                    {image.filename}
                    {" — Page "}
                    {image.page_number}
                  </figcaption>
                </figure>
              );
            },
          )}
        </section>
      )}

      {webImages.length > 0 && (
        <section>
          <h4>
            Web Images
          </h4>

          {webImages.map(
            (image) => (
              <figure
                key={image.image_url}
              >
                <img
                  src={image.image_url}
                  alt={image.title}
                />

                <figcaption>
                  <a
                    href={image.source_url}
                    target="_blank"
                    rel="noreferrer"
                  >
                    {image.title}
                  </a>
                </figcaption>
              </figure>
            ),
          )}
        </section>
      )}

      {animations.length > 0 && (
        <section>
          <h4>
            Educational Animations
          </h4>

          {animations.map(
            (animation) => (
              <article
                key={animation.video_id}
              >
                <a
                  href={animation.video_url}
                  target="_blank"
                  rel="noreferrer"
                >
                  <img
                    src={
                      animation.thumbnail_url
                    }
                    alt={animation.title}
                  />

                  <p>
                    {animation.title}
                  </p>
                </a>

                <small>
                  {animation.channel_name}
                </small>
              </article>
            ),
          )}
        </section>
      )}

      {!isLoading
        && pdfImages.length === 0
        && webImages.length === 0
        && animations.length === 0 && (
          <p>
            Select media from an EduVision response.
          </p>
        )}
    </aside>
  );
}