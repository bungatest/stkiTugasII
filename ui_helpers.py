# ══════════════════════════════════════════════════════════════
# FLOWBITE ICONS & LIGHT THEME HELPERS
# ══════════════════════════════════════════════════════════════

import streamlit as st

# Light theme color palette
COLORS = {
    # Backgrounds
    "bg_primary": "#FFFFFF",
    "bg_secondary": "#F9FAFB",
    "bg_tertiary": "#F3F4F6",
    "bg_light": "#FAFBFC",
    
    # Text
    "text_primary": "#111827",
    "text_secondary": "#6B7280",
    "text_tertiary": "#9CA3AF",
    
    # Accents
    "blue": "#3B82F6",
    "blue_light": "#DBEAFE",
    "green": "#10B981",
    "green_light": "#DCFCE7",
    "red": "#EF4444",
    "red_light": "#FEE2E2",
    "amber": "#F59E0B",
    "amber_light": "#FEF3C7",
    
    # Borders
    "border": "#E5E7EB",
    "border_light": "#F3F4F6",
}

# Flowbite SVG Icons (inline)
ICONS = {
    "search": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>',
    "plus": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4"></path></svg>',
    "trash": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>',
    "play": '<svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"></path></svg>',
    "refresh": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path></svg>',
    "undo": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 15L3 9m0 0l6-6M3 9h12a6 6 0 010 12h-3"></path></svg>',
    "settings": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z" /><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"></path></svg>',
    "info": '<svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clip-rule="evenodd"></path></svg>',
    "warning": '<svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"></path></svg>',
    "check": '<svg class="w-4 h-4" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clip-rule="evenodd"></path></svg>',
    "link": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.658 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"></path></svg>',
    "arrow_right": '<svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path></svg>',
}

def flowbite_icon(name: str) -> str:
    """Return Flowbite SVG icon as HTML"""
    return ICONS.get(name, "")

def badge_operator(op: str, color: str = "blue") -> str:
    """Create styled badge for operator with light theme"""
    color_map = {
        "AND": {"bg": "#DBEAFE", "text": "#1E40AF", "border": "#93C5FD"},
        "OR": {"bg": "#FEF3C7", "text": "#92400E", "border": "#FCD34D"},
        "NOT": {"bg": "#FEE2E2", "text": "#991B1B", "border": "#FECACA"},
        "PAREN": {"bg": "#DDD6FE", "text": "#3730A3", "border": "#C4B5FD"},
        "(": {"bg": "#DDD6FE", "text": "#3730A3", "border": "#C4B5FD"},
        ")": {"bg": "#DDD6FE", "text": "#3730A3", "border": "#C4B5FD"},
    }
    
    colors = color_map.get(op, color_map["OR"])
    
    return f'<span style="background-color: {colors["bg"]}; color: {colors["text"]}; padding: 4px 12px; border-radius: 6px; font-weight: 600; margin: 2px 3px; display: inline-block; font-family: monospace; font-size: 0.85em; border: 1px solid {colors["border"]};">{op}</span>'

def alert_box(message: str, alert_type: str = "info") -> str:
    """Create styled alert box with light theme"""
    alert_map = {
        "info": {
            "bg": "#DBEAFE",
            "border": "#93C5FD",
            "text": "#1E40AF",
            "icon": "info"
        },
        "warning": {
            "bg": "#FEF3C7",
            "border": "#FCD34D",
            "text": "#92400E",
            "icon": "warning"
        },
        "error": {
            "bg": "#FEE2E2",
            "border": "#FECACA",
            "text": "#991B1B",
            "icon": "warning"
        },
        "success": {
            "bg": "#DCFCE7",
            "border": "#86EFAC",
            "text": "#166534",
            "icon": "check"
        }
    }
    
    alert = alert_map.get(alert_type, alert_map["info"])
    icon = flowbite_icon(alert["icon"])
    
    return f'''
    <div style="
        background-color: {alert['bg']};
        border-left: 4px solid {alert['border']};
        padding: 12px 16px;
        border-radius: 8px;
        margin: 12px 0;
        color: {alert['text']};
    ">
        <p style="margin: 0; font-weight: 600; font-size: 0.95em;">
            {icon} {message}
        </p>
    </div>
    '''

def card_container(content: str, border: bool = True) -> str:
    """Create styled card container with light theme"""
    border_style = f"border: 1px solid {COLORS['border']};" if border else ""
    
    return f'''
    <div style="
        background-color: {COLORS['bg_primary']};
        {border_style}
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    ">
        {content}
    </div>
    '''

def button_style(button_type: str = "primary") -> str:
    """Get button styling for light theme"""
    styles = {
        "primary": "background: #3B82F6; color: white; padding: 8px 16px; border-radius: 8px; border: none; cursor: pointer; font-weight: 600; box-shadow: 0 2px 4px rgba(59,130,246,0.3);",
        "secondary": "background: #F3F4F6; color: #111827; padding: 8px 16px; border-radius: 8px; border: 1px solid #E5E7EB; cursor: pointer; font-weight: 600;",
        "danger": "background: #EF4444; color: white; padding: 8px 16px; border-radius: 8px; border: none; cursor: pointer; font-weight: 600;",
    }
    return styles.get(button_type, styles["primary"])

def heading_style(level: int = 1) -> dict:
    """Get heading styling for light theme"""
    sizes = {
        1: {"size": "28px", "weight": 700},
        2: {"size": "24px", "weight": 700},
        3: {"size": "20px", "weight": 600},
        4: {"size": "16px", "weight": 600},
    }
    style = sizes.get(level, sizes[1])
    return {
        "size": style["size"],
        "weight": style["weight"],
        "color": COLORS["text_primary"],
    }
