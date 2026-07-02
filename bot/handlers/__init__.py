from telegram.ext import Application

from .start import register_start_handlers
from .about import register_about_handlers
from .education import register_education_handlers
from .skills import register_skills_handlers
from .portfolio import register_portfolio_handlers
from .certificates import register_certificates_handlers
from .cv import register_cv_handlers
from .gallery import register_gallery_handlers
from .contact import register_contact_handlers
from .social import register_social_handlers


def register_all_handlers(app: Application) -> None:
    """Barcha handlerlarni Application'ga ro'yxatdan o'tkazadi."""
    register_start_handlers(app)
    register_about_handlers(app)
    register_education_handlers(app)
    register_skills_handlers(app)
    register_portfolio_handlers(app)
    register_certificates_handlers(app)
    register_cv_handlers(app)
    register_gallery_handlers(app)
    register_contact_handlers(app)
    register_social_handlers(app)
