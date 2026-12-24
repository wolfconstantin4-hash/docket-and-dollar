"""Topic labels for pending cases, keyed by (state, utility, service) as in data/pending.py.
Same topic names as _T in data/extras.py. When a case is decided, review these labels and move
them to the decision row (extras.py _T), then delete the entry here. The build stops if a key
matches no pending case."""

PENDING_TOPICS = {
    ('MI', 'DTE Electric', 'Electric'): ['Data centers and large loads'],
    ('MN', 'Minnesota Power (ALLETE)', 'Electric'): ['Data centers and large loads'],
    ('NM', 'El Paso Electric (New Mexico)', 'Electric'): ['Data centers and large loads', 'Low-income customers'],
    ('MN', 'CenterPoint Energy Minnesota Gas', 'Gas'): ['Multi-year rate plan'],
    ('CA', 'Pacific Gas and Electric', 'Electric'): ['Multi-year rate plan'],
    ('CA', 'Southern California Gas', 'Gas'): ['Multi-year rate plan'],
    ('IN', 'Duke Energy Indiana', 'Electric'): ['Multi-year rate plan'],
    ('OH', 'Ohio Edison / Cleveland Electric Illuminating / Toledo Edison', 'Electric'): ['Multi-year rate plan'],
    ('OH', 'Columbia Gas of Ohio', 'Gas'): ['Multi-year rate plan', 'Riders and surcharges'],
    ('WA', 'Puget Sound Energy', 'Electric'): ['Multi-year rate plan'],
    ('WA', 'Puget Sound Energy', 'Gas'): ['Multi-year rate plan'],
    ('WA', 'Cascade Natural Gas', 'Gas'): ['Multi-year rate plan'],
    ('AZ', 'Southwest Gas (Arizona)', 'Gas'): ['Formula rates and annual adjusters'],
    ('AR', 'Entergy Arkansas', 'Electric'): ['Formula rates and annual adjusters', 'Low-income customers'],
    ('KY', 'Columbia Gas of Kentucky', 'Gas'): ['Riders and surcharges'],
    ('MO', 'Spire Missouri', 'Gas'): ['Riders and surcharges'],
    ('TX', 'Southwestern Electric Power (Texas)', 'Electric'): ['Riders and surcharges'],
    ('CT', 'Connecticut Light & Power (Eversource)', 'Electric'): ['Storm and wildfire costs'],
    ('OK', 'Oklahoma Gas and Electric', 'Electric'): ['Low-income customers'],
    ('IN', 'Indiana Michigan Power', 'Electric'): ['Data centers and large loads', 'Multi-year rate plan', 'Future test year'],
    ('FL', 'Florida City Gas', 'Gas'): ['Riders and surcharges', 'Future test year', 'Storm and wildfire costs'],
    ('DE', 'Delmarva Power (Delaware)', 'Electric'): ['Riders and surcharges', 'Low-income customers'],
    ('NH', 'Liberty Utilities (EnergyNorth Natural Gas)', 'Gas'): ['Multi-year rate plan', 'Riders and surcharges', 'Low-income customers'],
    ('WY', 'Rocky Mountain Power (Wyoming)', 'Electric'): ['Storm and wildfire costs', 'Riders and surcharges', 'Future test year'],
    ('ND', 'Northern States Power (North Dakota gas)', 'Gas'): ['Future test year'],
    ('NM', 'Southwestern Public Service (New Mexico)', 'Electric'): ['Future test year'],
    ('NC', 'Dominion Energy North Carolina', 'Electric'): ['Riders and surcharges'],
    ('NM', 'New Mexico Gas Company', 'Gas'): ['Low-income customers'],
}
