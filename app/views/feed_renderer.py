from app.utils.logger import get_logger

logger = get_logger(__name__)


class FeedRenderer:

    def render(self, feed: list) -> None:
        for event in feed:
            try:
                line = event.render()
                print(line)
                logger.info("feed_rendered | %s", line)
            except Exception as e:
                logger.error("feed_render_failed | event_id=%s error=%s", event.id, e)
