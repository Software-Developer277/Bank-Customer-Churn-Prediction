# Bank Müştərilərinin İtkisi Proqnozu (End-to-End ML)
Bank müştərilərinin xidmətdən imtina etmə ehtimalını proqnozlaşdırmaq üçün hazırlanmış maşın öyrənməsi və data analitikası layihəsi.
## Layihənin İş Axını 
1. **Kəşfiyyat Xarakterli Data Analizi (EDA):** 10,000 müştəri qeydi üzərində məlumat strukturunun yoxlanılması və əsas itki meyillərinin `Matplotlib` və `Seaborn` ilə vizuallaşdırılması.
2. **Yeni Əlamətlərin Yaradılması (Feature Engineering):** Modelin proqnozlaşdırma gücünü artırmaq üçün balans-maaş nisbəti (`BalanceSalaryRatio`) və müştəri müddəti-yaş nisbəti (`TenureByAge`) kimi analitik dəyişənlərin əlavə edilməsi.
3. **Modelin Öyrədilməsi və Qiymətləndirilməsi:** `StandardScaler` ilə miqyaslama və sinif balansı tənzimlənmiş `RandomForestClassifier` alqoritmi ilə modelin qurulması.
  ## Əsas Nəticələr
   **Dəqiqlik (Accuracy):** 89%
   **ROC-AUC Göstəricisi:** 0.73
   **Həlledici Faktorlar:** Müştərinin yaşı ('Age'), təxmini gəliri('EstimatedSalary'), kredit Bakı('CreditScore') və 'TenureByAge' göstəricisi müştəri itkisinə ən çox təsir edən amillərdir
 ## Vizuallaşdırma

 ### Şəhərlər üzrə müştəri itkisinin paylanması
 ![Şəhərlər üzrə müştəri itkisi](seherler_uzre_itki.png)  
 
 ### Yaş göstəricisinin müştəri itkisinə təsiri
 ![Yaş və müştəri itkisi](yas_ve_itki.png)
 
 ### Müştəri itkisinə təsir edən əsas faktorlar
 ![Əsas faktorlar](esas_faktorlar.png) 
 
 ## İstifadə Olunan Texnologiyalar
 `Python` • `Pandas` • `NumPy` • `Scikit-learn` • `Matplotlib` • `Seaborn`
