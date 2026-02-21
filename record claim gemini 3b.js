const puppeteer = require('puppeteer'); // v23.0.0 or later

(async () => {
    const browser = await puppeteer.launch();
    const page = await browser.newPage();
    const timeout = 5000;
    page.setDefaultTimeout(timeout);

    {
        const targetPage = page;
        await targetPage.setViewport({
            width: 1365,
            height: 945
        })
    }
    {
        const targetPage = page;
        await targetPage.goto('chrome://new-tab-page/');
    }
    {
        const targetPage = page;
        await targetPage.goto('https://www.coursera.org/google-certificates/google-ai?irclickid=W7HVoJQM3xycT8uSdBVaZQHVUkux5jQK1yHpxE0&irgwc=1&af');
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator("section.css-oe48t8 [data-test='enroll-button-label']"),
            targetPage.locator('::-p-xpath(//*[@data-test=\\"enroll-button-label\\"])'),
            targetPage.locator(":scope >>> section.css-oe48t8 [data-test='enroll-button-label']")
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 86,
                y: 16,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Google Continue with Google) >>>> ::-p-aria([role=\\"generic\\"])'),
            targetPage.locator('#cds-react-aria3936927863-\\:r0\\: button:nth-of-type(1) > span'),
            targetPage.locator('::-p-xpath(//*[@data-testid=\\"scroll-container\\"]/div[2]/section/section/div[1]/section/button[1]/span)'),
            targetPage.locator(':scope >>> #cds-react-aria3936927863-\\:r0\\: button:nth-of-type(1) > span'),
            targetPage.locator('::-p-text(Continue with Google)')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 44.890625,
                y: 10,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/v3/signin/accountchooser?access_type=offline&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&include_granted_scopes=true&redirect_uri=https%3A%2F%2Fwww.coursera.org%2Fapi%2Fthirdpartyauth.v1%2Foauth%2Fgoogle%2Fcallback&response_type=code&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&state=dyOhz1ZQWq4ptkMQPJ6pEJhnY7qeMr1ouAJv1csWLyb7ZVqp_Ygc6o-9OudOY_iE4nykeltUEitjAFSEkwuJOg.pRF-TGIPUE8soRboQG-yvQ.Z342ShYzbgLNV-RD9DdvWwGExuJEDwjwleGHfZ41WSi8ChlH0S07yugxBZQNXNGFS4ufXv9QY-noE0B11dlqjp1p32R2-KGGsF9SIjxUTSDqxNBOC3qffJHYXaQIoWv0VugjJN9jiXrYesC1t98i_NZ3mkEuP1XR4cya1Fz7bqYynNzbx7xQ5afezW-NRxYNqnK4NCSSqlLma4BehPd9VW1AGWpJ89aHKduakulYsls&dsh=S136952805%3A1771684883113055&o2v=2&service=lso&flowName=GeneralOAuthFlow&opparams=%253F&continue=https%3A%2F%2Faccounts.google.com%2Fsignin%2Foauth%2Fconsent%3Fauthuser%3Dunknown%26part%3DAJi8hAM_379II7-mDPvc3BjZiu5mfaGaD7QkqW7XPjoEP8s2eva91HDar73JJ6TOk-5FYAdKA8jL-cz7b59oe-2BqYZYPV-W3JNjwBNhEFNx6BBevAtEk1GLwlxmDFpOmRqHwuXrHw1aQ68QaiUBGIESVsdguyEBft_MOxI1herkeWM53BiFpUkFKv0rICI43lq17DFbhpb7xxg75rsl32RSv2Qo0_AjBqDVnl5jjSkA3wsQOPT948CoLz5kapj1uANw15b0ILayi855TGlmcfMJNvw7MnZqt0GjrDT4Fq4xQq80GkZ3joQSxe4nppm-nEC6QAbWSkuZULD67FDqT_2GlHQfUUL-wVk-gMdjt0Vbx7fWg85_LcKSnlS9z6AYKs1l9ccu0Hni3LTRIX0-K8KS_6XvXwTfWK4_ZR09VxaAsDPTkp8bHg_vOPg_BTq-3cMLGIVfmdIPrACoiyTImElFcyqIfHHNVA%26flowName%3DGeneralOAuthFlow%26as%3DS136952805%253A1771684883113055%26client_id%3D672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com%26requestPath%3D%252Fsignin%252Foauth%252Fconsent%23&app_domain=https%3A%2F%2Fwww.coursera.org', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Gunakan akun lain)'),
            targetPage.locator('li.mIVEJc > div'),
            targetPage.locator('::-p-xpath(//*[@id=\\"yDmH0d\\"]/c-wiz/main/div[2]/div/div/div[1]/span/section/div/div/div/div/ul/li[2]/div)'),
            targetPage.locator(':scope >>> li.mIVEJc > div')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 237,
                y: 14,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/v3/signin/accountchooser?access_type=offline&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&include_granted_scopes=true&redirect_uri=https%3A%2F%2Fwww.coursera.org%2Fapi%2Fthirdpartyauth.v1%2Foauth%2Fgoogle%2Fcallback&response_type=code&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&state=dyOhz1ZQWq4ptkMQPJ6pEJhnY7qeMr1ouAJv1csWLyb7ZVqp_Ygc6o-9OudOY_iE4nykeltUEitjAFSEkwuJOg.pRF-TGIPUE8soRboQG-yvQ.Z342ShYzbgLNV-RD9DdvWwGExuJEDwjwleGHfZ41WSi8ChlH0S07yugxBZQNXNGFS4ufXv9QY-noE0B11dlqjp1p32R2-KGGsF9SIjxUTSDqxNBOC3qffJHYXaQIoWv0VugjJN9jiXrYesC1t98i_NZ3mkEuP1XR4cya1Fz7bqYynNzbx7xQ5afezW-NRxYNqnK4NCSSqlLma4BehPd9VW1AGWpJ89aHKduakulYsls&dsh=S136952805%3A1771684883113055&o2v=2&service=lso&flowName=GeneralOAuthFlow&opparams=%253F&continue=https%3A%2F%2Faccounts.google.com%2Fsignin%2Foauth%2Fconsent%3Fauthuser%3Dunknown%26part%3DAJi8hAM_379II7-mDPvc3BjZiu5mfaGaD7QkqW7XPjoEP8s2eva91HDar73JJ6TOk-5FYAdKA8jL-cz7b59oe-2BqYZYPV-W3JNjwBNhEFNx6BBevAtEk1GLwlxmDFpOmRqHwuXrHw1aQ68QaiUBGIESVsdguyEBft_MOxI1herkeWM53BiFpUkFKv0rICI43lq17DFbhpb7xxg75rsl32RSv2Qo0_AjBqDVnl5jjSkA3wsQOPT948CoLz5kapj1uANw15b0ILayi855TGlmcfMJNvw7MnZqt0GjrDT4Fq4xQq80GkZ3joQSxe4nppm-nEC6QAbWSkuZULD67FDqT_2GlHQfUUL-wVk-gMdjt0Vbx7fWg85_LcKSnlS9z6AYKs1l9ccu0Hni3LTRIX0-K8KS_6XvXwTfWK4_ZR09VxaAsDPTkp8bHg_vOPg_BTq-3cMLGIVfmdIPrACoiyTImElFcyqIfHHNVA%26flowName%3DGeneralOAuthFlow%26as%3DS136952805%253A1771684883113055%26client_id%3D672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com%26requestPath%3D%252Fsignin%252Foauth%252Fconsent%23&app_domain=https%3A%2F%2Fwww.coursera.org', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Email atau nomor telepon)'),
            targetPage.locator('#identifierId'),
            targetPage.locator('::-p-xpath(//*[@id=\\"identifierId\\"])'),
            targetPage.locator(':scope >>> #identifierId')
        ])
            .setTimeout(timeout)
            .fill('anastasyanuna5@gmail.com');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/v3/signin/accountchooser?access_type=offline&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&include_granted_scopes=true&redirect_uri=https%3A%2F%2Fwww.coursera.org%2Fapi%2Fthirdpartyauth.v1%2Foauth%2Fgoogle%2Fcallback&response_type=code&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&state=dyOhz1ZQWq4ptkMQPJ6pEJhnY7qeMr1ouAJv1csWLyb7ZVqp_Ygc6o-9OudOY_iE4nykeltUEitjAFSEkwuJOg.pRF-TGIPUE8soRboQG-yvQ.Z342ShYzbgLNV-RD9DdvWwGExuJEDwjwleGHfZ41WSi8ChlH0S07yugxBZQNXNGFS4ufXv9QY-noE0B11dlqjp1p32R2-KGGsF9SIjxUTSDqxNBOC3qffJHYXaQIoWv0VugjJN9jiXrYesC1t98i_NZ3mkEuP1XR4cya1Fz7bqYynNzbx7xQ5afezW-NRxYNqnK4NCSSqlLma4BehPd9VW1AGWpJ89aHKduakulYsls&dsh=S136952805%3A1771684883113055&o2v=2&service=lso&flowName=GeneralOAuthFlow&opparams=%253F&continue=https%3A%2F%2Faccounts.google.com%2Fsignin%2Foauth%2Fconsent%3Fauthuser%3Dunknown%26part%3DAJi8hAM_379II7-mDPvc3BjZiu5mfaGaD7QkqW7XPjoEP8s2eva91HDar73JJ6TOk-5FYAdKA8jL-cz7b59oe-2BqYZYPV-W3JNjwBNhEFNx6BBevAtEk1GLwlxmDFpOmRqHwuXrHw1aQ68QaiUBGIESVsdguyEBft_MOxI1herkeWM53BiFpUkFKv0rICI43lq17DFbhpb7xxg75rsl32RSv2Qo0_AjBqDVnl5jjSkA3wsQOPT948CoLz5kapj1uANw15b0ILayi855TGlmcfMJNvw7MnZqt0GjrDT4Fq4xQq80GkZ3joQSxe4nppm-nEC6QAbWSkuZULD67FDqT_2GlHQfUUL-wVk-gMdjt0Vbx7fWg85_LcKSnlS9z6AYKs1l9ccu0Hni3LTRIX0-K8KS_6XvXwTfWK4_ZR09VxaAsDPTkp8bHg_vOPg_BTq-3cMLGIVfmdIPrACoiyTImElFcyqIfHHNVA%26flowName%3DGeneralOAuthFlow%26as%3DS136952805%253A1771684883113055%26client_id%3D672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com%26requestPath%3D%252Fsignin%252Foauth%252Fconsent%23&app_domain=https%3A%2F%2Fwww.coursera.org', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('div.TNTaPb span'),
            targetPage.locator('::-p-xpath(//*[@id=\\"identifierNext\\"]/div/button/span)'),
            targetPage.locator(':scope >>> div.TNTaPb span'),
            targetPage.locator('::-p-text(Berikutnya)')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 46.546875,
                y: 1,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/v3/signin/accountchooser?access_type=offline&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&include_granted_scopes=true&redirect_uri=https%3A%2F%2Fwww.coursera.org%2Fapi%2Fthirdpartyauth.v1%2Foauth%2Fgoogle%2Fcallback&response_type=code&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&state=dyOhz1ZQWq4ptkMQPJ6pEJhnY7qeMr1ouAJv1csWLyb7ZVqp_Ygc6o-9OudOY_iE4nykeltUEitjAFSEkwuJOg.pRF-TGIPUE8soRboQG-yvQ.Z342ShYzbgLNV-RD9DdvWwGExuJEDwjwleGHfZ41WSi8ChlH0S07yugxBZQNXNGFS4ufXv9QY-noE0B11dlqjp1p32R2-KGGsF9SIjxUTSDqxNBOC3qffJHYXaQIoWv0VugjJN9jiXrYesC1t98i_NZ3mkEuP1XR4cya1Fz7bqYynNzbx7xQ5afezW-NRxYNqnK4NCSSqlLma4BehPd9VW1AGWpJ89aHKduakulYsls&dsh=S136952805%3A1771684883113055&o2v=2&service=lso&flowName=GeneralOAuthFlow&opparams=%253F&continue=https%3A%2F%2Faccounts.google.com%2Fsignin%2Foauth%2Fconsent%3Fauthuser%3Dunknown%26part%3DAJi8hAM_379II7-mDPvc3BjZiu5mfaGaD7QkqW7XPjoEP8s2eva91HDar73JJ6TOk-5FYAdKA8jL-cz7b59oe-2BqYZYPV-W3JNjwBNhEFNx6BBevAtEk1GLwlxmDFpOmRqHwuXrHw1aQ68QaiUBGIESVsdguyEBft_MOxI1herkeWM53BiFpUkFKv0rICI43lq17DFbhpb7xxg75rsl32RSv2Qo0_AjBqDVnl5jjSkA3wsQOPT948CoLz5kapj1uANw15b0ILayi855TGlmcfMJNvw7MnZqt0GjrDT4Fq4xQq80GkZ3joQSxe4nppm-nEC6QAbWSkuZULD67FDqT_2GlHQfUUL-wVk-gMdjt0Vbx7fWg85_LcKSnlS9z6AYKs1l9ccu0Hni3LTRIX0-K8KS_6XvXwTfWK4_ZR09VxaAsDPTkp8bHg_vOPg_BTq-3cMLGIVfmdIPrACoiyTImElFcyqIfHHNVA%26flowName%3DGeneralOAuthFlow%26as%3DS136952805%253A1771684883113055%26client_id%3D672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com%26requestPath%3D%252Fsignin%252Foauth%252Fconsent%23&app_domain=https%3A%2F%2Fwww.coursera.org', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Masukkan sandi)'),
            targetPage.locator('div.YqLCIe input'),
            targetPage.locator('::-p-xpath(//*[@id=\\"password\\"]/div[1]/div/div[1]/input)'),
            targetPage.locator(':scope >>> div.YqLCIe input')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 306,
                y: 32,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/v3/signin/accountchooser?access_type=offline&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&include_granted_scopes=true&redirect_uri=https%3A%2F%2Fwww.coursera.org%2Fapi%2Fthirdpartyauth.v1%2Foauth%2Fgoogle%2Fcallback&response_type=code&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&state=dyOhz1ZQWq4ptkMQPJ6pEJhnY7qeMr1ouAJv1csWLyb7ZVqp_Ygc6o-9OudOY_iE4nykeltUEitjAFSEkwuJOg.pRF-TGIPUE8soRboQG-yvQ.Z342ShYzbgLNV-RD9DdvWwGExuJEDwjwleGHfZ41WSi8ChlH0S07yugxBZQNXNGFS4ufXv9QY-noE0B11dlqjp1p32R2-KGGsF9SIjxUTSDqxNBOC3qffJHYXaQIoWv0VugjJN9jiXrYesC1t98i_NZ3mkEuP1XR4cya1Fz7bqYynNzbx7xQ5afezW-NRxYNqnK4NCSSqlLma4BehPd9VW1AGWpJ89aHKduakulYsls&dsh=S136952805%3A1771684883113055&o2v=2&service=lso&flowName=GeneralOAuthFlow&opparams=%253F&continue=https%3A%2F%2Faccounts.google.com%2Fsignin%2Foauth%2Fconsent%3Fauthuser%3Dunknown%26part%3DAJi8hAM_379II7-mDPvc3BjZiu5mfaGaD7QkqW7XPjoEP8s2eva91HDar73JJ6TOk-5FYAdKA8jL-cz7b59oe-2BqYZYPV-W3JNjwBNhEFNx6BBevAtEk1GLwlxmDFpOmRqHwuXrHw1aQ68QaiUBGIESVsdguyEBft_MOxI1herkeWM53BiFpUkFKv0rICI43lq17DFbhpb7xxg75rsl32RSv2Qo0_AjBqDVnl5jjSkA3wsQOPT948CoLz5kapj1uANw15b0ILayi855TGlmcfMJNvw7MnZqt0GjrDT4Fq4xQq80GkZ3joQSxe4nppm-nEC6QAbWSkuZULD67FDqT_2GlHQfUUL-wVk-gMdjt0Vbx7fWg85_LcKSnlS9z6AYKs1l9ccu0Hni3LTRIX0-K8KS_6XvXwTfWK4_ZR09VxaAsDPTkp8bHg_vOPg_BTq-3cMLGIVfmdIPrACoiyTImElFcyqIfHHNVA%26flowName%3DGeneralOAuthFlow%26as%3DS136952805%253A1771684883113055%26client_id%3D672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com%26requestPath%3D%252Fsignin%252Foauth%252Fconsent%23&app_domain=https%3A%2F%2Fwww.coursera.org', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Masukkan sandi)'),
            targetPage.locator('div.YqLCIe input'),
            targetPage.locator('::-p-xpath(//*[@id=\\"password\\"]/div[1]/div/div[1]/input)'),
            targetPage.locator(':scope >>> div.YqLCIe input')
        ])
            .setTimeout(timeout)
            .fill('maindepan');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/v3/signin/accountchooser?access_type=offline&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&include_granted_scopes=true&redirect_uri=https%3A%2F%2Fwww.coursera.org%2Fapi%2Fthirdpartyauth.v1%2Foauth%2Fgoogle%2Fcallback&response_type=code&scope=https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email+https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile&state=dyOhz1ZQWq4ptkMQPJ6pEJhnY7qeMr1ouAJv1csWLyb7ZVqp_Ygc6o-9OudOY_iE4nykeltUEitjAFSEkwuJOg.pRF-TGIPUE8soRboQG-yvQ.Z342ShYzbgLNV-RD9DdvWwGExuJEDwjwleGHfZ41WSi8ChlH0S07yugxBZQNXNGFS4ufXv9QY-noE0B11dlqjp1p32R2-KGGsF9SIjxUTSDqxNBOC3qffJHYXaQIoWv0VugjJN9jiXrYesC1t98i_NZ3mkEuP1XR4cya1Fz7bqYynNzbx7xQ5afezW-NRxYNqnK4NCSSqlLma4BehPd9VW1AGWpJ89aHKduakulYsls&dsh=S136952805%3A1771684883113055&o2v=2&service=lso&flowName=GeneralOAuthFlow&opparams=%253F&continue=https%3A%2F%2Faccounts.google.com%2Fsignin%2Foauth%2Fconsent%3Fauthuser%3Dunknown%26part%3DAJi8hAM_379II7-mDPvc3BjZiu5mfaGaD7QkqW7XPjoEP8s2eva91HDar73JJ6TOk-5FYAdKA8jL-cz7b59oe-2BqYZYPV-W3JNjwBNhEFNx6BBevAtEk1GLwlxmDFpOmRqHwuXrHw1aQ68QaiUBGIESVsdguyEBft_MOxI1herkeWM53BiFpUkFKv0rICI43lq17DFbhpb7xxg75rsl32RSv2Qo0_AjBqDVnl5jjSkA3wsQOPT948CoLz5kapj1uANw15b0ILayi855TGlmcfMJNvw7MnZqt0GjrDT4Fq4xQq80GkZ3joQSxe4nppm-nEC6QAbWSkuZULD67FDqT_2GlHQfUUL-wVk-gMdjt0Vbx7fWg85_LcKSnlS9z6AYKs1l9ccu0Hni3LTRIX0-K8KS_6XvXwTfWK4_ZR09VxaAsDPTkp8bHg_vOPg_BTq-3cMLGIVfmdIPrACoiyTImElFcyqIfHHNVA%26flowName%3DGeneralOAuthFlow%26as%3DS136952805%253A1771684883113055%26client_id%3D672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com%26requestPath%3D%252Fsignin%252Foauth%252Fconsent%23&app_domain=https%3A%2F%2Fwww.coursera.org', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        const promises = [];
        const startWaitingForEvents = () => {
            promises.push(targetPage.waitForNavigation());
        }
        await puppeteer.Locator.race([
            targetPage.locator('div.TNTaPb span'),
            targetPage.locator('::-p-xpath(//*[@id=\\"passwordNext\\"]/div/button/span)'),
            targetPage.locator(':scope >>> div.TNTaPb span'),
            targetPage.locator('::-p-text(Berikutnya)')
        ])
            .setTimeout(timeout)
            .on('action', () => startWaitingForEvents())
            .click({
              offset: {
                x: 58.546875,
                y: 12,
              },
            });
        await Promise.all(promises);
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://accounts.google.com/signin/oauth/id?authuser=1&part=AJi8hAOwEHzAlIgLWyfeDxJtfpXrvkFvsDcZMuDXaVrTN5ulKVlxDTQy9sOJYc6EktgoNLc5pSDLeUzzLk3a0Dm6yw_hf1ev1pz4weN4WC0pC8io8jvYSSBmN97-BW9-HAICgDD9u94IuA781Worv0XWqY42NbqhURwjcVsW0Nu8lJ3D43V_Oibd-pmDCq8NDmN03t_37it6CpgiGwoTVmUNRKzYqi4kI9-jCv96x32oFPSg9TCGqJoAr9fLaEoh6fD4ca6vAnadt9lbZxwTkChDAeCpDZpZNh4hZAlIvzk60TDKiN6jwc81emJYWm_zfng-sqxjeKwNeLhDp7xVm1HQNEXoFdcSdoXsR-tmzKPmvi_tDil-RAWCOkAjJVVOjANJuzvJ5cnnoGUjW2p09PSSlkChHnwh1c_70Xr5jb5k3q1NB0yJd159CP0jdOME8gSqoFuukLPj0XnIqBfIh9P8G1hJlLVuqF1sMholowPYetkLna-0ZyGNeJ2kAoH9XHxz7GR_9R2v6-87_MgCXTx4MlmzY_kYSuCkSKsqq8WE6j1A7MQHBPbhjf7pIFIBvbYZyqwdSqFJBcoIqGHUJimC7obKhfWFzntcw-MTC64YEC5nHFt2BlUdjxasNrnd0bbe-KLIebN9xwy8ElWeQNE8EUVR1yPL4bI8tmaVN_VsANvfsn9kicaSSildxYvSEM0Zhp6ykmWZxQSjabKEGo9BwIel4MECTYXBAr_6wCxvYTBEaUodxJ_X0ka7PSUKuAzXyHCsUCyDXqX2XjB-Q7pCTrvKxzKuW3O_kV97VM5QtiIMo3RyL15CyoK73xW90gNc36OnFJauBErP3tQ0h6uSfynb5DAXCA&flowName=GeneralOAuthFlow&as=S136952805%3A1771684883113055&client_id=672984054134-dk85on9as32e3nccuc4lutvu7hl2nafr.apps.googleusercontent.com&rapt=AEjHL4P5olptdYnELstIM_QbNpQaqP54tB1yquR0zMLOnW1ThoBvc-I8YWBxUNdQMUi7Dwhr1aR542uFqxlOKZ4AQzeBUb2YXOvrtJAD_6YlD35sJilT81c&requestPath=%2Fsignin%2Foauth%2Fconsent', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('div.JYXaTc > div > div > div:nth-of-type(2) div.VfPpkd-RLmnJb'),
            targetPage.locator('::-p-xpath(//*[@id=\\"yDmH0d\\"]/c-wiz/main/div[3]/div/div/div[2]/div/div/button/div[3])'),
            targetPage.locator(':scope >>> div.JYXaTc > div > div > div:nth-of-type(2) div.VfPpkd-RLmnJb')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 107.5,
                y: 39.3125,
              },
            });
    }
    {
        const targetPage = page;
        const promises = [];
        const startWaitingForEvents = () => {
            promises.push(targetPage.waitForNavigation());
        }
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Start Free Trial)'),
            targetPage.locator('#rc-TopLevelModal button'),
            targetPage.locator('::-p-xpath(//*[@data-testid=\\"subscription-enroll-modal\\"]/span/div/div[3]/div[1]/div[2]/button)'),
            targetPage.locator(':scope >>> #rc-TopLevelModal button')
        ])
            .setTimeout(timeout)
            .on('action', () => startWaitingForEvents())
            .click({
              offset: {
                x: 96,
                y: 21.5,
              },
            });
        await Promise.all(promises);
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('div.Select-placeholder'),
            targetPage.locator('::-p-xpath(//*[@id=\\"react-select-cc-country--value\\"]/div[1])'),
            targetPage.locator(':scope >>> div.Select-placeholder'),
            targetPage.locator('::-p-text(Select your country)')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 171,
                y: 22,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(COUNTRY)'),
            targetPage.locator('#cc-country'),
            targetPage.locator('::-p-xpath(//*[@id=\\"cc-country\\"])'),
            targetPage.locator(':scope >>> #cc-country')
        ])
            .setTimeout(timeout)
            .fill('pakistan');
    }
    {
        const targetPage = page;
        await targetPage.keyboard.down('Enter');
    }
    {
        const targetPage = page;
        await targetPage.keyboard.up('Enter');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Card Number)'),
            targetPage.locator('#payment-numberInput'),
            targetPage.locator('::-p-xpath(//*[@id=\\"payment-numberInput\\"])'),
            targetPage.locator(':scope >>> #payment-numberInput')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 142,
                y: 11.203125,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Card Number)'),
            targetPage.locator('#payment-numberInput'),
            targetPage.locator('::-p-xpath(//*[@id=\\"payment-numberInput\\"])'),
            targetPage.locator(':scope >>> #payment-numberInput')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 109,
                y: 11.203125,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Card Number)'),
            targetPage.locator('#payment-numberInput'),
            targetPage.locator('::-p-xpath(//*[@id=\\"payment-numberInput\\"])'),
            targetPage.locator(':scope >>> #payment-numberInput')
        ])
            .setTimeout(timeout)
            .fill('6224792557858080');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.down('Tab');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.up('Tab');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Expiration Date MM / YY)'),
            targetPage.locator('#payment-expiryInput'),
            targetPage.locator('::-p-xpath(//*[@id=\\"payment-expiryInput\\"])'),
            targetPage.locator(':scope >>> #payment-expiryInput')
        ])
            .setTimeout(timeout)
            .fill('01 / 34');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://js.stripe.com/v3/elements-inner-payment-af-control-0d068bf3d99178bcf3904efdbb0724f8.html', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Security Code)'),
            targetPage.locator('#payment-cvcInput'),
            targetPage.locator('::-p-xpath(//*[@id=\\"payment-cvcInput\\"])'),
            targetPage.locator(':scope >>> #payment-cvcInput')
        ])
            .setTimeout(timeout)
            .fill('876');
    }
    {
        const targetPage = page;
        const promises = [];
        const startWaitingForEvents = () => {
            promises.push(targetPage.waitForNavigation());
        }
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Start Free Trial)'),
            targetPage.locator('#rendered-content div:nth-of-type(4) button'),
            targetPage.locator('::-p-xpath(//*[@data-testid=\\"social-proof-payments-page-container\\"]/div[2]/div[2]/div[4]/div[1]/div/div/div[1]/div/button)'),
            targetPage.locator(':scope >>> #rendered-content div:nth-of-type(4) button'),
            targetPage.locator('::-p-text(Start Free Trial)')
        ])
            .setTimeout(timeout)
            .on('action', () => startWaitingForEvents())
            .click({
              offset: {
                x: 195,
                y: 7.53125,
              },
            });
        await Promise.all(promises);
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Start the course)'),
            targetPage.locator('div.css-7gfojk button'),
            targetPage.locator('::-p-xpath(//*[@data-testid=\\"day-one-onboarding-modal\\"]/div[2]/div/div/div[3]/button)'),
            targetPage.locator(':scope >>> div.css-7gfojk button')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 61.75,
                y: 37,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Continue) >>>> ::-p-aria([role=\\"generic\\"])'),
            targetPage.locator('#cds-react-aria5536843875-\\:r48\\: span'),
            targetPage.locator('::-p-xpath(//*[@data-testid=\\"scroll-container\\"]/div[3]/button/span)'),
            targetPage.locator(':scope >>> #cds-react-aria5536843875-\\:r48\\: span'),
            targetPage.locator('::-p-text(Continue)')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 50.5,
                y: 8.5,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('#cds-react-aria5536843875-\\:r1l\\:-accordion-header > div'),
            targetPage.locator('::-p-xpath(//*[@id=\\"cds-react-aria5536843875-:r1l:-accordion-header\\"]/div)'),
            targetPage.locator(':scope >>> #cds-react-aria5536843875-\\:r1l\\:-accordion-header > div')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 229,
                y: 14,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('div.css-7yp8ma > div > div:nth-of-type(2) li:nth-of-type(3) div.css-u7fh1q'),
            targetPage.locator('::-p-xpath(//*[@id=\\"cds-react-aria5536843875-:r1l:-accordion-panel\\"]/div/div/ul/li[3]/div/a/div/div[2]/div[1])'),
            targetPage.locator(':scope >>> div.css-7yp8ma > div > div:nth-of-type(2) li:nth-of-type(3) div.css-u7fh1q'),
            targetPage.locator('::-p-text(Redeem your Google)')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 156,
                y: 10,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('#cds-react-aria5536843875-\\:r4s\\:-base-label-text'),
            targetPage.locator('::-p-xpath(//*[@id=\\"cds-react-aria5536843875-:r4s:-base-label-text\\"])'),
            targetPage.locator(':scope >>> #cds-react-aria5536843875-\\:r4s\\:-base-label-text'),
            targetPage.locator('::-p-text(I agree to use)')
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 99,
                y: 7,
              },
            });
    }
    {
        const targetPage = page;
        await puppeteer.Locator.race([
            targetPage.locator('::-p-aria(Launch app. Opens in new window)'),
            targetPage.locator("[data-testid='main-content-row'] div.cds-4 button"),
            targetPage.locator('::-p-xpath(//*[@data-testid=\\"lti-launch-form\\"]/button)'),
            targetPage.locator(":scope >>> [data-testid='main-content-row'] div.cds-4 button")
        ])
            .setTimeout(timeout)
            .click({
              offset: {
                x: 78,
                y: 10,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://google-career-certificates.saritasa.cloud/ai-pro/', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await puppeteer.Locator.race([
            targetPage.locator('div.content > div'),
            targetPage.locator('::-p-xpath(/html/body/section/div/div[2]/div)'),
            targetPage.locator(':scope >>> div.content > div')
        ])
            .setTimeout(timeout)
            .click({
              delay: 1174.5999999642372,
              offset: {
                x: 737.5,
                y: 14.53125,
              },
            });
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://google-career-certificates.saritasa.cloud/ai-pro/', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.down('Control');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://google-career-certificates.saritasa.cloud/ai-pro/', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.down('Control');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://google-career-certificates.saritasa.cloud/ai-pro/', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.down('c');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://google-career-certificates.saritasa.cloud/ai-pro/', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.up('c');
    }
    {
        const target = await browser.waitForTarget(t => t.url() === 'https://google-career-certificates.saritasa.cloud/ai-pro/', { timeout });
        const targetPage = await target.page();
        targetPage.setDefaultTimeout(timeout);
        await targetPage.keyboard.up('Control');
    }

    await browser.close();

})().catch(err => {
    console.error(err);
    process.exit(1);
});
