"""Vault custody ledger — client safe-keeping records."""

import json
import os
from copy import deepcopy

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
VAULT_FILE = os.path.join(DATA_DIR, 'vault.json')

VAULT_LEDGER_FIELDS = (
    'tracking_code', 'transaction_code', 'depositor_name', 'depositor_title',
    'next_of_kin', 'next_of_kin_title', 'deposit_date', 'item_deposited',
    'item_weight', 'item_class', 'deposit_purpose', 'monthly_charge',
    'agent_name', 'vault_number', 'agent_id', 'membership_type', 'insurance',
    'account_status', 'account_status_class', 'clearance_assessment',
    'outstanding_clearance_fee', 'valuation_reference', 'recent_payment_date',
    'recent_payment_amount', 'recent_payment_mode', 'recent_payment_source',
    'receipt_number', 'initial_payment_date', 'initial_payment_source',
    'initial_receipt_number', 'custody_location', 'ledger_reference', 'last_verified',
    'tracking_reference', 'estate_reference', 'estate_representative', 'additional_family_claimant',
    'registered_owner_1', 'registered_owner_2', 'ownership_status',
    'deceased_account_holder', 'estate_documentation_status', 'ownership_verification_status',
    'verification_status', 'reporting_year',
    'gold_deposit_year', 'diamond_deposit_year', 'gold_troy_weight',
    'gold_gross_weight', 'gold_purity', 'gold_reconciliation_note', 'gold_valuation',
    'gold_valuation_source', 'gold_valuation_status', 'gold_inventory_reference', 'number_of_bars',
    'diamond_inventory_reference', 'diamond_inventory', 'diamond_stone_count', 'diamond_individual_weight',
    'diamond_aggregate_weight', 'diamond_valuation', 'combined_indicative_value',
    'historical_period_gold', 'historical_period_diamonds', 'initial_payment_note',
    'diamond_reconciliation_note', 'diamond_valuation_status', 'valuation_note',
    'asset_summary_note', 'clearance_assessment_note', 'balance_note', 'recent_payment_note',
    'valuation_status', 'initial_payment_asset', 'initial_payment_amount', 'initial_monthly_rate',
    'initial_coverage_period', 'diamond_addition_year', 'initial_settlement_share',
    'initial_settlement_amount', 'instalment_share', 'instalment_balance',
    'instalment_method', 'instalment_amount', 'payment_commencement_date',
    'final_settlement_date', 'settlement_agreement_status', 'release_authorization_status',
    'authorized_beneficiary', 'prepared_by', 'statement_reference', 'accounting_note',
    'custody_agreement_reference', 'agent_title', 'agent_department', 'agent_repository',
    'agent_assignment_date', 'agent_responsibility', 'payment_reference', 'payment_purpose',
    'payment_coverage', 'payment_recorded_by', 'payment_bank', 'payment_bank_location',
    'payment_bank_founded', 'project_record_notice', 'custody_account_designation',
    'probate_court', 'probate_address', 'probate_case_reference', 'probate_grant_date',
    'probate_validity', 'probate_petitioner', 'probate_attorney', 'probate_objector',
    'probate_co_heirs', 'probate_judge', 'probate_clerk',
)
BAR_REGISTER_FIELDS = (
    'bar_reference', 'serial_number', 'brand', 'refiner', 'gross_weight', 'assay', 'fine_weight',
    'manufacture_date', 'custody_value',
)
DIAMOND_REGISTER_FIELDS = (
    'stone_reference', 'cut_shape', 'individual_weight', 'aggregate_weight',
    'custody_value', 'valuation_status',
)
CUSTODY_EVENT_FIELDS = (
    'date', 'time', 'title', 'event_status', 'event', 'details', 'reference', 'from_location',
    'to_location', 'custodian', 'seal_number',
)

DEFAULT_VAULTS = {
    'CG201609SP': {
        'tracking_code': 'CG201609SP',
        'tracking_reference': 'WV-EST-1978-00482',
        'transaction_code': 'WVIL/EST/2026/00117',
        'depositor_name': 'Padgett Kann Manuel',
        'depositor_title': 'Original depositor · deceased',
        'deceased_account_holder': 'Padgett Kann Manuel',
        'estate_representative': 'Mary P. Daves',
        'additional_family_claimant': 'Ashley Daves · co-heir',
        'registered_owner_1': 'Mary P. Daves',
        'registered_owner_2': 'Ashley Daves',
        'ownership_status': 'Certificate of inheritance recorded',
        'next_of_kin': 'Mary P. Daves',
        'next_of_kin_title': 'First daughter and main successor',
        'deposit_date': '1998',
        'item_deposited': 'Gold bullion and natural loose diamonds',
        'item_weight': '74 kg gold · approximately 2,379.16 troy oz · 95 g diamonds',
        'item_class': 'Historical estate custody · separate asset classes',
        'deposit_purpose': 'Historical custody and estate reconciliation',
        'monthly_charge': '€294.87 per month',
        'agent_name': 'Heinrich Matthias Vogel',
        'agent_title': 'Senior Custody Operations Officer',
        'agent_id': 'WV-AG-0148',
        'agent_department': 'Private Vault Operations',
        'agent_repository': 'Munich Secure Bullion Repository',
        'agent_assignment_date': '12 January 1998',
        'agent_responsibility': 'Historical custody administration',
        'vault_number': 'Munich custody facility',
        'membership_type': 'Private Estate Custody',
        'insurance': 'Coverage subject to policy schedule',
        'account_status': 'Financial clearance pending',
        'account_status_class': 'pending',
        'clearance_assessment': '€99,076.32 (28-year estimate at €294.87 per month)',
        'outstanding_clearance_fee': 'Pending reconciliation',
        'valuation_reference': 'USD 20,000,000.00 combined indicative declared value',
        'recent_payment_date': '09 January 1998',
        'recent_payment_amount': '€2,000.00',
        'recent_payment_mode': 'Bank payment · historical account record',
        'recent_payment_source': 'Deutsche Bank, Berlin',
        'receipt_number': 'WV-RCP-1998-0001',
        'initial_payment_date': '09 January 1998',
        'initial_payment_source': 'Deutsche Bank, Berlin',
        'initial_receipt_number': 'WV-RCP-1998-0001',
        'custody_location': 'Munich, Germany · Westminster Vaults and Investment LTD',
        'ledger_reference': 'WVIL/PV/1978/00482',
        'estate_reference': 'WVIL/EST/2026/00117',
        'statement_reference': 'WVIL-STS-2026-00117',
        'last_verified': '09 December 2026',
        'prepared_by': 'Authorized Custody Administration',
        'reporting_year': '2026',
        'gold_deposit_year': '1998',
        'diamond_deposit_year': '2000',
        'historical_period_gold': '28 years · 1998–2026',
        'historical_period_diamonds': '26 years · 2000–2026',
        'verification_status': 'Succession record received · custody and financial verification pending',
        'estate_documentation_status': 'Certificate of inheritance · received',
        'ownership_verification_status': 'Estate succession recorded · custody record review pending',
        'authorized_beneficiary': 'Mary P. Daves and Ashley Daves · co-heirs',
        'release_authorization_status': 'Pending completion of financial clearance and release review',
        'settlement_agreement_status': 'Proposed allocation · written terms and signatures pending',
        'custody_agreement_reference': 'WVIL/PV/1978/00482',
        'custody_account_designation': 'Registered custody account',
        'probate_court': 'Munich Local Court · Probate Court',
        'probate_address': 'Maxburgstraße 4, 80333 Munich, Germany',
        'probate_case_reference': '61 VI 4812/25',
        'probate_grant_date': '4 November 2025',
        'probate_validity': '1 year 6 months',
        'probate_petitioner': 'Mary P. Daves · First Daughter and Main Successor',
        'probate_attorney': 'Attorney Mrs. Devlyn Ann Roch · Hale Morrison Legal Chambers',
        'probate_objector': 'Lukas T. Padgette · Brother and Business Partner',
        'probate_co_heirs': 'Mrs. Helena Padgette · Ashley Daves',
        'probate_judge': 'Dr. Weber',
        'probate_clerk': 'Meier · Clerk of the Court Registry',
        'payment_reference': 'DB-BER-98-002481',
        'payment_purpose': 'Initial gold bullion custody charges',
        'payment_coverage': 'Approximately 24 months',
        'payment_recorded_by': 'Historical Accounts Department',
        'payment_bank': 'Deutsche Bank',
        'payment_bank_location': 'Berlin, Germany',
        'payment_bank_founded': 'Founded in Berlin in 1870',
        'project_record_notice': 'Account record: custody details, payments and balances remain subject to independent verification. This is not an official custody or financial statement.',
        'asset_summary_note': 'Two declared asset categories · gold bullion and natural diamonds',
        'clearance_assessment_note': 'Arithmetic estimate only: €294.87 × 336 months. Historical rates and contract terms require verification.',
        'balance_note': 'Actual balance cannot be established without the historical rate schedule and verified payment records.',
        'recent_payment_note': 'Initial payment entry in the account record.',
        'gold_gross_weight': '74 kg',
        'gold_purity': '99.999 fine',
        'gold_troy_weight': 'Approximately 2,379.16 troy oz (converted from 74 kg gross weight)',
        'gold_reconciliation_note': 'Conversion of 74 kg using 31.1035 grams per troy ounce, rounded to two decimal places.',
        'gold_inventory_reference': 'WV-GOLD-1998-0001–0074',
        'number_of_bars': '74 × 1 kg',
        'gold_valuation': 'USD 9,000,000 (indicative)',
        'gold_valuation_source': 'goldmarket.fr · market reference',
        'gold_valuation_status': 'Pending independent appraisal',
        'diamond_inventory_reference': 'WV-DIA-2000-00475',
        'diamond_inventory': '95 × 5-carat stones',
        'diamond_stone_count': '95 stones',
        'diamond_individual_weight': '5.0 carats per stone',
        'diamond_aggregate_weight': '475 carats / 95 grams',
        'diamond_reconciliation_note': '475 carats equals 95 grams. The 95 × 5-carat stone allocation should be checked against the accepted inventory schedule.',
        'diamond_valuation': 'USD 11,000,000 (indicative)',
        'diamond_valuation_status': 'Pending gemological verification',
        'combined_indicative_value': 'USD 20,000,000.00',
        'valuation_note': 'Declared indicative valuation; not a certified market appraisal. Independent appraisal and gemological verification remain pending.',
        'clearance_entries': [
            {
                'date': '09 January 1998',
                'entry': 'Initial gold custody payment',
                'reference': 'DB-BER-98-002481 · WV-RCP-1998-0001',
                'charge': '€2,000.00',
                'payment': '€2,000.00',
                'balance_due': '€0.00',
            },
            {
                'date': '2026',
                'entry': '28-year custody-charge estimate',
                'reference': 'WVIL/EST/2026/00117',
                'charge': '€99,076.32 (arithmetic estimate)',
                'payment': 'Not applied; payment history requires reconciliation',
                'balance_due': 'Not established',
            },
        ],
        'initial_payment_asset': 'Gold bullion',
        'initial_payment_amount': '€2,000.00',
        'initial_monthly_rate': '€83.33 per month',
        'initial_coverage_period': 'Approximately 24 months',
        'initial_payment_note': 'The 1998 payment entry corresponds to the 1998 gold custody start and is not deducted from the 1998–2026 estimate.',
        'diamond_addition_year': 'Natural loose diamonds added in 2000',
        'initial_settlement_share': '80% (proposed)',
        'initial_settlement_amount': '€79,261.06 (80% of the arithmetic estimate; not an agreed settlement)',
        'instalment_share': '20% (proposed)',
        'instalment_balance': '€19,815.26 (20% of the arithmetic estimate; not an agreed settlement)',
        'instalment_method': 'Monthly instalments (proposed)',
        'instalment_amount': 'To be agreed in writing',
        'payment_commencement_date': 'To be agreed in writing',
        'final_settlement_date': 'To be determined by the signed payment agreement',
        'accounting_note': 'Arithmetic only: €294.87 × 28 years × 12 months = €99,076.32. The 80% / 20% split is €79,261.06 / €19,815.26. This estimate assumes the current monthly rate applied unchanged for 336 months; it is not a verified debt or agreed settlement. Confirm historical rates, invoices, payments and contract terms.',
        'bar_inventory': [
            {
                'bar_reference': 'WV-GOLD-1998-0001–0074',
                'serial_number': '0001–0074',
                'brand': 'Not specified in the custody record',
                'refiner': 'Not specified in the custody record',
                'gross_weight': '74 kg total',
                'assay': '99.999 fine',
                'fine_weight': 'Approximately 73.999 kg (derived at declared purity)',
                'manufacture_date': 'Not specified in the custody record',
                'custody_value': 'USD 9,000,000 combined indicative asset value',
            },
        ],
        'diamond_inventory': [
            {
                'stone_reference': 'WV-DIA-2000-00475',
                'cut_shape': 'Not specified in the custody record',
                'individual_weight': '5.0 carats',
                'aggregate_weight': '475 carats / 95 grams',
                'custody_value': 'USD 11,000,000 combined indicative asset value',
                'valuation_status': 'Pending gemological verification',
            },
        ],
        'custody_events': [
            {
                'date': '1998', 'time': 'Not recorded',
                'title': 'Initial gold bullion deposit', 'event_status': 'Historical custody event',
                'event': 'Gold bullion received into custody',
                'details': 'Gold bullion recorded in custody under the registered estate account.',
                'reference': 'WVIL/PV/1978/00482',
                'from_location': 'Not recorded',
                'to_location': 'Munich, Germany · Westminster Vaults and Investment LTD',
                'custodian': 'Heinrich Matthias Vogel · assignment begins 12 January 1998',
                'seal_number': 'Not recorded',
            },
            {
                'date': '12 January 1998', 'time': 'Not recorded',
                'title': 'Custody agent assigned', 'event_status': 'Assignment record',
                'event': 'Heinrich Matthias Vogel assigned to the estate custody account',
                'details': 'Senior Custody Operations Officer · Private Vault Operations · Historical custody administration.',
                'reference': 'WV-AG-0148',
                'from_location': 'Private Vault Operations',
                'to_location': 'Munich, Germany · Westminster Vaults and Investment LTD',
                'custodian': 'Heinrich Matthias Vogel · WV-AG-0148',
                'seal_number': 'Not applicable to personnel assignment',
            },
            {
                'date': '2000', 'time': 'Not recorded',
                'title': 'Natural diamond addition', 'event_status': 'Historical custody event',
                'event': 'Natural loose diamonds added to the custody account',
                'details': 'Natural diamonds recorded as an addition to the custody account.',
                'reference': 'WVIL/PV/1978/00482',
                'from_location': 'Not recorded',
                'to_location': 'Munich, Germany · Westminster Vaults and Investment LTD',
                'custodian': 'Heinrich Matthias Vogel · WV-AG-0148',
                'seal_number': 'Not recorded',
            },
            {
                'date': '2026', 'time': 'Not recorded',
                'title': 'Estate notification received', 'event_status': 'Estate administration',
                'event': 'Estate notification and request for account reconciliation',
                'details': 'Estate representatives requested a review of the historical custody record and associated account.',
                'reference': 'WVIL/EST/2026/00117',
                'from_location': 'Not recorded',
                'to_location': 'Estate account file',
                'custodian': 'Authorized Custody Administration',
                'seal_number': 'Not applicable to this record event',
            },
            {
                'date': '2026', 'time': 'Not recorded',
                'title': 'Succession documentation reviewed', 'event_status': 'Succession record received',
                'event': 'Estate documents accepted and successor ownership recorded',
                'details': 'Mary P. Daves and Ashley Daves are recorded as registered successor owners following review of the estate documentation.',
                'reference': 'WVIL/EST/2026/00117',
                'from_location': 'Not recorded',
                'to_location': 'Estate account file',
                'custodian': 'Authorized Custody Administration',
                'seal_number': 'Not applicable to this record event',
            },
            {
                'date': 'Pending', 'time': 'Not scheduled',
                'title': 'Financial clearance and asset-release review', 'event_status': 'Pending',
                'event': 'Complete financial reconciliation and release authorization review',
                'details': 'The proposed settlement terms require written agreement. Asset release remains pending completion of the applicable review.',
                'reference': 'WVIL/EST/2026/00117',
                'from_location': 'Not applicable · review pending',
                'to_location': 'Not applicable · review pending',
                'custodian': 'Authorized Custody Administration',
                'seal_number': 'Not applicable to this record event',
            },
        ],
    },
}


def normalize_vault_code(code):
    return (code or '').strip().upper()


def _load_from_disk():
    if not os.path.exists(VAULT_FILE):
        return deepcopy(DEFAULT_VAULTS)
    try:
        with open(VAULT_FILE, encoding='utf-8') as handle:
            data = json.load(handle)
        if isinstance(data, dict):
            merged = deepcopy(DEFAULT_VAULTS)
            for key, record in data.items():
                norm = normalize_vault_code(key)
                merged[norm] = {**merged.get(norm, {}), **record, 'tracking_code': norm}
            return merged
    except (json.JSONDecodeError, OSError):
        pass
    return deepcopy(DEFAULT_VAULTS)


def _save_to_disk():
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(VAULT_FILE, 'w', encoding='utf-8') as handle:
        json.dump(_vaults, handle, indent=2)


_vaults = _load_from_disk()
if not os.path.exists(VAULT_FILE):
    _save_to_disk()


def get_vault(code):
    global _vaults
    if os.path.exists(VAULT_FILE):
        try:
            mtime = os.path.getmtime(VAULT_FILE)
            cached = getattr(get_vault, '_cache_mtime', None)
            if cached != mtime:
                _vaults = _load_from_disk()
                get_vault._cache_mtime = mtime
        except OSError:
            pass
    record = _vaults.get(normalize_vault_code(code))
    if not record:
        return None
    return deepcopy(record)


def is_vault_code(code):
    return normalize_vault_code(code) in _vaults


def upsert_vault(code, payload):
    key = normalize_vault_code(code)
    if not key:
        return None

    existing = _vaults.get(key, {'tracking_code': key})
    merged = deepcopy(existing)
    for field, value in (payload or {}).items():
        merged[field] = deepcopy(value)
    merged['tracking_code'] = key
    _vaults[key] = merged
    _save_to_disk()
    return deepcopy(merged)
