import logging

from cloudinary_storage.storage import MediaCloudinaryStorage

logger = logging.getLogger(__name__)


class GameFileCloudinaryStorage(MediaCloudinaryStorage):
    def __init__(self, *args, **kwargs):
        kwargs['resource_type'] = 'raw'
        super().__init__(*args, **kwargs)

    def _save(self, name, content):
        try:
            return super()._save(name, content)
        except Exception:
            logger.exception(
                "CLOUDINARY RAW UPLOAD FAILED: %s", name
            )
            raise