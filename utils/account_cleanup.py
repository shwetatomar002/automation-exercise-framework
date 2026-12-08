"""Best-effort removal of a test account through the site's own UI,
so that registration tests do not leave accounts behind."""
from selenium.common.exceptions import WebDriverException

from utils.logger import get_logger

log = get_logger("cleanup")


def delete_current_account(driver) -> bool:
    """Deletes the account of the currently logged-in user. Never raises."""
    from pages.base_page import BasePage
    try:
        deleted = BasePage(driver).delete_account().is_account_deleted()
        log.info("Account deleted through UI: %s", deleted)
        return deleted
    except WebDriverException as exc:
        log.warning("Account clean-up failed (%s). Record this as a limitation.", type(exc).__name__)
        return False
