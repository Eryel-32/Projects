function maskEmail (email) {
  const index = email.indexOf("@");

  const firstLetter = email[0];
  const lastLetter = email[index - 1];
  const censure = "*".repeat(index - 2);

  return firstLetter + censure + lastLetter + email.slice(index);
}

const email = "apple.pie@example.com";

console.log(maskEmail(email));