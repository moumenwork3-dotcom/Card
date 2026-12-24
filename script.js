// Edit your details here (then update contact.vcf to match)
const CONFIG = {
  name: "Moumen Ahmed",
  company: "ABCO Group",
  department: "Planning Dept – SV Dept",
  mobile: "01223166975",
  intl: "+201223166975",
  ext: "122-121",
  email: "mail-moumen.ahmed@abcogrp.com",
  logo: ""   // e.g. "logo.png"
};

const $ = id => document.getElementById(id);
["name","company","department","mobile","intl","ext","email"].forEach(k => $(k).textContent = CONFIG[k]);
document.title = `${CONFIG.name} | ${CONFIG.company}`;
$("call").href = `tel:${CONFIG.mobile}`;
$("whatsapp").href = `https://wa.me/${CONFIG.intl.replace(/\D/g, "")}`;
$("mail").href = `mailto:${CONFIG.email}`;
if (CONFIG.logo) Object.assign($("logo"), { src: CONFIG.logo, alt: CONFIG.company, hidden: false });
