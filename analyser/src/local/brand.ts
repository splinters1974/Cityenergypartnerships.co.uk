/**
 * Brand: City Energy Partnerships, the public build of the analyser for the
 * website. The logo is embedded as data so the page needs nothing beside it
 * and the PDFs carry it too.
 */
import { HHI_LOGO, HHI_LOGO_ASPECT } from './hhiLogo';

/** The public build: anyone can use it, so no company "prepares" anything. */
export const IS_HHI = true;

/** The name in running text. */
export const COMPANY = 'City Energy Partnerships';
/** The name as it signs off ("By …"). */
export const COMPANY_FULL = 'City Energy Partnerships';
/** How a customer edition credits its maker ("Energy dashboard …"). */
export const PREPARED = 'made with City Energy Partnerships';
/** Who set the locked parts of a customer edition. */
export const SET_BY = 'whoever made this dashboard';

/** Action blue and money aqua-green, as on the website. */
export const BRAND_ACCENT = '#0E6E6B';
export const BRAND_GREEN = '#2F7D32';

/** The logo, and its width / height for placing it without distortion. */
export const LOGO = HHI_LOGO;
export const LOGO_ASPECT = HHI_LOGO_ASPECT;

/**
 * Attribution carried by every download in the public build: PDFs (every
 * page), Excel (top of every sheet and the file properties), chart images
 * and customer dashboards. Free use is for the user's own organisation;
 * producing work for clients needs a licence (see /terms on the website).
 */
export const SITE_URL_SHORT = 'cityenergypartnerships.co.uk';
export const ATTRIBUTION = 'Made with City Energy Partnerships · cityenergypartnerships.co.uk';
export const LICENCE_NOTE = 'Free to use for your own organisation. Producing work for clients needs a licence: cityenergypartnerships.co.uk/terms';
