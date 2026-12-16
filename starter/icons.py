"""Shared decorative vector symbols. Every icon has an adjacent text label."""
paths = {
'Today':'M4 5h16v16H4z M8 3v4m8-4v4M4 10h16M8 15l3 3 5-5',
'Contacts':'M16 8a4 4 0 1 1-8 0 4 4 0 0 1 8 0M4 21a8 7 0 0 1 16 0',
'Leads':'M3 4h18l-7 9v6l-4 2v-8z',
'Accounts':'M3 21h18M5 21V3h10v18M15 9h4v12M9 7h2m-2 4h2m-2 4h2',
'Deals':'M3 18l6-7 4 4 8-10m-7 0h7v7',
'Tasks':'M3 6l2 2 4-4M3 13l2 2 4-4M3 20l2 2 4-4M12 6h9m-9 7h9m-9 7h9',
'Tickets':'M3 5h18v5a2 2 0 0 0 0 4v5H3v-5a2 2 0 0 0 0-4z M15 5v2m0 4v2m0 4v2',
'Invoices':'M5 3h14v18l-3-2-4 2-4-2-3 2zM9 8h6m-6 4h6m-6 4h3',
'Articles':'M12 6Q8 3 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14',
'Wholesale':'M3 7l9-5 9 5v10l-9 5-9-5zM3 7l9 5 9-5m-9 5v10M8 4l9 5',
'Creative services':'M3 7h5l2-3h4l2 3h5v13H3zM16 13a4 4 0 1 1-8 0 4 4 0 0 1 8 0',
'Consulting':'M3 7h18v13H3zM9 7V4h6v3M3 11q9 4 18 0M12 12v3',
'Software services':'M7 7l-5 5 5 5M17 7l5 5-5 5M14 4l-4 16',
'Sales routine':'M3 20V9m6 11V4m6 16v-6m6 6V6',
'Customer care':'M4 13V11a8 8 0 0 1 16 0v6q0 4-8 4M4 12h3v5H4zM17 12h3v5h-3z'}
def icon(label):
    return f'<svg class="glyph" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{paths[label]}"/></svg>' if label in paths else ''
