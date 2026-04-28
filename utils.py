"""utils.py — CRU RSPON Dash · All shared utilities"""
import json, os, re
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import requests

COLOR_CRU      = ["#2aada7","#c87070","#a8c840","#e84040","#909090","#9cdcd8","#d88585","#c8e878","#a6a6a6","#f5a623"]
COLOR_KEMENKES = ["#1db2a2","#dbdf08","#297b85","#29bace","#62ec4a"]
import pathlib as _pathlib
_BASE = _pathlib.Path(__file__).parent.resolve()
DATA_FILE = str(_BASE / "projects.json")
USERS = {"admin":{"password":"admin123","role":"admin"},"viewer":{"password":"viewer123","role":"viewer"}}
RESEARCH_TYPE_OPTS = ["","ISR – Uji Klinik","ISR – Non Uji Klinik (termasuk Validasi Alkes)","IIR – Uji Klinik","IIR – Non Uji Klinik"]
STUDY_AREA_OPTS = ["","Obat / Drug","Vaksin / Vaccine","Alat Kesehatan / Medical Device","Obat Tradisional / Suplemen","Prosedur Klinis","Diagnostik / Laboratorium","Epidemiologi / Observasional","Lainnya"]
FS_STATUS_OPTS      = ["","Under Review by CRU","Site Qualification","Site Selected","Not Selected"]
CTA_STATUS_OPTS     = ["","Under Review by Sponsor","Under Review by Site","Completed"]
ETHICAL_STATUS_OPTS = ["","Belum Diajukan","Submitted","Under Review","Approved","Revision Required","Rejected"]
PPUK_STATUS_OPTS    = ["","Belum Diajukan","Submitted","Under Review","Approved","Rejected","Tidak Diperlukan"]
RESEARCH_STATUS_OPTS = ["","Feasibility Study","Study Start-Up","Enrolment – Ongoing","Enrolment – Stopped","Data Analysis","Study Report","Publication","Completed","Terminated"]
SITE_TYPE_OPTS       = ["","Single Site","Multisite","Multicountry"]
ENROLMENT_STATUS_OPTS = ["","Ongoing","Stopped","Completed","Not Started"]

LANG = {
    "ID": {
        "title":"Dashboard Penelitian Klinik","subtitle":"Sistem Monitoring Uji Klinik & Penelitian",
        "home_sub":"Monitoring status dan progres seluruh penelitian klinik","all_years":"Semua Tahun",
        "stat_total":"Total Penelitian","stat_agreement":"Review Agreement","stat_ongoing":"Ongoing","stat_report":"Study Report",
        "sign_in":"Masuk","invalid_login":"Username atau password salah","login_hint":"Demo: admin/admin123 · viewer/viewer123",
        "tab_flowchart":"📊 Flowchart","tab_detail":"📝 Detail Lengkap","tab_tat":"⏱️ TAT",
        "last_update":"Terakhir diperbarui","not_found":"Penelitian tidak ditemukan.",
        "col_var":"Variabel","col_value":"Nilai",
        "fc_step1":"LANGKAH 1 · FEASIBILITY STUDY","fc_step2":"LANGKAH 2 · PERSETUJUAN",
        "fc_step3":"LANGKAH 3 · ENROLMENT","fc_step4":"LANGKAH 4 · PELAPORAN & PUBLIKASI",
        "fc_pks":"PKS / CTA","fc_etik":"Persetujuan Etik","fc_ppuk":"PPUK",
        "fc_data":"Analisis Data","fc_report":"Study Report","fc_pub":"Publikasi",
        "lbl_status":"Status","lbl_tat":"TAT","lbl_note":"Ket.",
        "save":"💾 Simpan","saved_ok":"Penelitian berhasil disimpan!","name_required":"Nama wajib diisi!",
        "new_project":"➕ Penelitian Baru","edit_project":"✏️ Edit",
        "sec_identity":"🏷️ Identitas Penelitian","sec_fs":"🔍 Feasibility Study",
        "sec_approval":"📋 Persetujuan","sec_execution":"⚙️ Pelaksanaan",
        "f_name":"Nama / Judul Penelitian *","f_year":"Tahun Mulai","f_type":"Jenis Penelitian",
        "f_topic":"Topik","f_area":"Area Studi","f_pi":"Principal Investigator",
        "f_sponsor":"Sponsor","f_donor":"Donor","f_cro":"CRO","f_site_type":"Tipe Site",
        "f_fs_status":"Status FS","f_fs_tat":"TAT FS (HK)","f_fs_tat_note":"Ket. TAT FS",
        "f_cta_status":"Status PKS/CTA","f_cta_tat":"TAT PKS (HK)","f_cta_tat_note":"Ket. TAT PKS",
        "f_ethical_status":"Status Etik","f_ethical_tat":"TAT Etik (HK)","f_ethical_tat_note":"Ket. TAT Etik",
        "f_ppuk_status":"Status PPUK","f_ppuk_tat":"TAT PPUK (HK)","f_ppuk_tat_note":"Ket. TAT PPUK",
        "f_research_status":"Status Penelitian","f_enrolment_status":"Status Enrolment",
        "f_enrolment_target":"Target Enrolment","f_enrolment_actual":"Enrolment Aktual",
        "f_enrolment_notes":"Catatan Enrolment","f_data_status":"Status Analisis Data",
        "f_data_notes":"Ket. Data","f_report_status":"Status Study Report","f_report_notes":"Ket. Report",
        "f_pub_status":"Status Publikasi","f_pub_notes":"Ket. Publikasi","f_notes":"Catatan Umum",
    },
    "EN": {
        "title":"Clinical Research Dashboard","subtitle":"Clinical Trial & Research Monitoring System",
        "home_sub":"Monitor status and progress of all clinical research","all_years":"All Years",
        "stat_total":"Total Research","stat_agreement":"Review Agreement","stat_ongoing":"Ongoing","stat_report":"Study Report",
        "sign_in":"Sign In","invalid_login":"Invalid username or password","login_hint":"Demo: admin/admin123 · viewer/viewer123",
        "tab_flowchart":"📊 Flowchart","tab_detail":"📝 Full Detail","tab_tat":"⏱️ TAT",
        "last_update":"Last updated","not_found":"Research not found.",
        "col_var":"Variable","col_value":"Value",
        "fc_step1":"STEP 1 · FEASIBILITY STUDY","fc_step2":"STEP 2 · APPROVALS",
        "fc_step3":"STEP 3 · ENROLMENT","fc_step4":"STEP 4 · REPORTING & PUBLICATION",
        "fc_pks":"CTA / PKS","fc_etik":"Ethics Approval","fc_ppuk":"PPUK",
        "fc_data":"Data Analysis","fc_report":"Study Report","fc_pub":"Publication",
        "lbl_status":"Status","lbl_tat":"TAT","lbl_note":"Note",
        "save":"💾 Save","saved_ok":"Research saved successfully!","name_required":"Name is required!",
        "new_project":"➕ New Research","edit_project":"✏️ Edit",
        "sec_identity":"🏷️ Research Identity","sec_fs":"🔍 Feasibility Study",
        "sec_approval":"📋 Approvals","sec_execution":"⚙️ Execution",
        "f_name":"Research Title *","f_year":"Start Year","f_type":"Research Type",
        "f_topic":"Topic","f_area":"Study Area","f_pi":"Principal Investigator",
        "f_sponsor":"Sponsor","f_donor":"Donor","f_cro":"CRO","f_site_type":"Site Type",
        "f_fs_status":"FS Status","f_fs_tat":"TAT FS (WD)","f_fs_tat_note":"TAT FS Note",
        "f_cta_status":"CTA Status","f_cta_tat":"TAT CTA (WD)","f_cta_tat_note":"TAT CTA Note",
        "f_ethical_status":"Ethics Status","f_ethical_tat":"TAT Ethics (WD)","f_ethical_tat_note":"TAT Ethics Note",
        "f_ppuk_status":"PPUK Status","f_ppuk_tat":"TAT PPUK (WD)","f_ppuk_tat_note":"TAT PPUK Note",
        "f_research_status":"Research Status","f_enrolment_status":"Enrolment Status",
        "f_enrolment_target":"Enrolment Target","f_enrolment_actual":"Actual Enrolment",
        "f_enrolment_notes":"Enrolment Notes","f_data_status":"Data Analysis Status",
        "f_data_notes":"Data Notes","f_report_status":"Study Report Status","f_report_notes":"Report Notes",
        "f_pub_status":"Publication Status","f_pub_notes":"Publication Notes","f_notes":"General Notes",
    },
}

def T(k, lang="ID"): return LANG.get(lang, LANG["ID"]).get(k, k)
def login_check(u, pw): user=USERS.get(u); return user["role"] if user and user["password"]==pw else None
def load_projects():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE,encoding="utf-8") as f: return json.load(f)
    return {}
def save_projects(data):
    with open(DATA_FILE,"w",encoding="utf-8") as f: json.dump(data,f,indent=2,ensure_ascii=False)

def phase_of(p):
    rs=(p.get("research_status") or "").lower()
    if "completed" in rs: return "completed"
    if "publication" in rs: return "publication"
    if "study report" in rs or "report" in rs: return "report"
    if "data" in rs: return "data"
    if "enrolment" in rs: return "enrolment"
    if "start-up" in rs or "startup" in rs: return "startup"
    if "feasibility" in rs: return "feasibility"
    if "terminated" in rs: return "stopped"
    if (p.get("fs_status") or "").lower(): return "feasibility"
    return "other"

def is_reviewing(p): return phase_of(p) in ("feasibility","startup")
def is_ongoing(p):   return phase_of(p) in ("enrolment","data")
def is_report(p):    return phase_of(p) in ("report","completed","publication")

def completion_pct(p):
    fields=["fs_status","cta_status","ethical_status","ppuk_status","enrolment_status","data_status","report_status","pub_status"]
    done=sum(1 for f in fields if any(x in (p.get(f,"") or "").lower() for x in ["completed","approved","selected","finished","done"]))
    return done*100//len(fields)

def sc(val):
    v=(val or "").lower()
    if any(x in v for x in ["completed","approved","selected","finished","done","tidak diperlukan"]): return "done"
    if any(x in v for x in ["ongoing","review","submitted","qualification","start","analysis","publication"]): return "ongoing"
    if any(x in v for x in ["stop","reject","not selected","terminated","stopped"]): return "stopped"
    return "pending"

def badge(label,val): return f'<span class="badge {sc(val)}">{label}: {val if val else "—"}</span>'
def tat_badge(tat_val):
    if not tat_val: return ""
    try:
        n=int(tat_val); cls="tat-ok" if n<=14 else "tat-warn"
        return f'<span class="tat-badge {cls}">{n} HK</span>'
    except: return f'<span class="tat-badge tat-warn">{tat_val}</span>'

def load_config(path=None):
    if path is None:
        path = str(_BASE / "config_proyek.json")
    try:
        with open(path,encoding="utf-8") as f: cfg=json.load(f)
        api_url=cfg.get("api_url","")
        tokens={p["nama"]:p["token"] for p in cfg["projects"] if p.get("nama") and p.get("token")} if "projects" in cfg else {k:v for k,v in cfg.items() if k!="api_url"}
        return api_url, tokens
    except: return None, None

def fetch_data(api_url, token):
    if not api_url or not token: return None
    try:
        r=requests.post(api_url,timeout=60,data={"token":token,"content":"record","format":"json","type":"flat","rawOrLabel":"label","rawOrLabelHeaders":"label","exportCheckboxLabel":"true","exportSurveyFields":"false","exportDataAccessGroups":"false","returnFormat":"json"})
        r.raise_for_status(); data=r.json()
        return pd.DataFrame(data) if data and isinstance(data,list) else None
    except: return None

_NA={"","nan","None","NaN","<NA>","none","null","NULL"}
def fill_unknown(df, exclude_cols=None):
    df=df.copy(); skip=set(exclude_cols or [])
    for col in df.columns:
        if col in skip: continue
        if df[col].dtype==object or str(df[col].dtype) in ("category","string"):
            df[col]=df[col].astype(str).str.strip().apply(lambda v:"Unknown" if v in _NA else v)
    return df

_TEAL="#2aada7"; _CORAL="#c87070"; _LIME="#a8c840"; _RED="#e84040"
CHART_THEME=dict(plot_bgcolor="#ffffff",paper_bgcolor="#ffffff",font=dict(family="DM Sans, sans-serif",color="#3d5a3d",size=12),margin=dict(t=44,b=36,l=40,r=20),showlegend=False)
AXIS_STYLE=dict(showgrid=True,gridcolor="#eef3ee",tickfont=dict(size=11),linecolor="#dde8dd",zeroline=False)
def _bl(title="",height=300): return dict(**CHART_THEME,height=height,title=dict(text=title,font=dict(size=13,color="#1a2b1a",family="Syne"),x=0,xanchor="left",pad=dict(b=6)))

def create_pie_with_count(df,col_name,display_name,colors):
    if col_name not in df.columns or df.empty: return None
    c=df[col_name].value_counts().reset_index()
    if c.empty: return None
    c.columns=[display_name,"Count"]; c["Legend"]=c[display_name].astype(str)+" ("+c["Count"].astype(str)+")"
    clr=colors if isinstance(colors,list) else [colors]
    fig=go.Figure(go.Pie(labels=c["Legend"],values=c["Count"],hole=0.42,marker_colors=(clr*10)[:len(c)],textinfo="percent",textfont=dict(size=11)))
    fig.update_layout(**_bl(display_name,320),legend=dict(orientation="h",font=dict(size=10),y=-0.22,x=0.5,xanchor="center"))
    return fig

def create_bar_with_count(df,col_name,display_name,colors,orientation="v"):
    if col_name not in df.columns or df.empty: return None
    # Filter nilai kosong/tidak diisi
    _EMPTY = {"","nan","None","NaN","none","null","NULL","Unknown","Tidak Diisi"," "}
    col_clean = df[col_name].astype(str).str.strip()
    col_clean = col_clean[~col_clean.isin(_EMPTY)]
    if col_clean.empty: return None
    c = col_clean.value_counts().reset_index(); c.columns=[display_name,"Count"]
    clr=(colors[0] if isinstance(colors,list) and colors else colors) or _TEAL
    if orientation=="h":
        n=len(c); height=max(280,52+n*36)
        fig=go.Figure(go.Bar(x=c["Count"],y=c[display_name],orientation="h",marker_color=clr,text=c["Count"],textposition="outside"))
        fig.update_layout(**_bl(display_name,height),yaxis=dict(**{**AXIS_STYLE,"showgrid":False},categoryorder="total ascending",automargin=True),xaxis=dict(**AXIS_STYLE,title="Count"))
    else:
        fig=go.Figure(go.Bar(x=c[display_name],y=c["Count"],orientation="v",marker_color=clr,text=c["Count"],textposition="outside"))
        fig.update_layout(**_bl(display_name,300),xaxis=dict(**{**AXIS_STYLE,"showgrid":False},tickangle=-30,categoryorder="total descending"),yaxis=dict(**AXIS_STYLE))
    fig.update_traces(textfont_size=11); return fig

def create_auto_range_bar(df,column,title,color_sequence,orientation="v"):
    if column not in df.columns or df.empty: return None
    tmp=df.dropna(subset=[column]).copy(); tmp[column]=pd.to_numeric(tmp[column],errors="coerce"); tmp=tmp.dropna(subset=[column])
    if tmp.empty: return None
    tmp["range"]=pd.cut(tmp[column],bins=5,precision=0).astype(str); dc=tmp["range"].value_counts().reset_index(); dc.columns=["Range","Count"]; dc=dc.sort_values("Range")
    clr=(color_sequence[0] if isinstance(color_sequence,list) else color_sequence) or _TEAL
    if orientation=="h":
        n=len(dc); height=max(280,52+n*36)
        fig=go.Figure(go.Bar(x=dc["Count"],y=dc["Range"],orientation="h",marker_color=clr,text=dc["Count"],textposition="outside"))
        fig.update_layout(**_bl(title,height),yaxis=dict(**AXIS_STYLE,categoryorder="trace",automargin=True),xaxis_title="Count")
    else:
        fig=go.Figure(go.Bar(x=dc["Range"],y=dc["Count"],orientation="v",marker_color=clr,text=dc["Count"],textposition="outside"))
        fig.update_layout(**_bl(title),xaxis=dict(**AXIS_STYLE),yaxis=dict(**AXIS_STYLE))
    fig.update_traces(textfont_size=11); return fig

def make_grouped_bar(df,col_label_pairs,title,colors=None):
    rows=[]
    for col,label in col_label_pairs:
        if col not in df.columns: continue
        vc=df[col].astype(str).value_counts().reset_index(); vc.columns=["Response","Count"]; vc["Category"]=label; rows.append(vc)
    if not rows: return None
    df_g=pd.concat(rows,ignore_index=True); palette=colors or COLOR_CRU; n_cats=df_g["Category"].nunique(); height=max(360,300+n_cats*20)
    fig=px.bar(df_g,x="Category",y="Count",color="Response",barmode="group",title=title,color_discrete_sequence=palette,text="Count")
    fig.update_traces(textposition="outside",textfont_size=11)
    fig.update_layout(**_bl(title,height),xaxis=dict(**{**AXIS_STYLE,"showgrid":False},tickangle=0),yaxis_title="Count",legend=dict(title="Response",orientation="h",y=-0.38,x=0.5,xanchor="center",font=dict(size=11)))
    return fig

def multi_col_bar(df,col_map,title,color):
    found,counts=[],[]
    for col,lbl in col_map.items():
        if col in df.columns:
            n=df[col].astype(str).isin(["1","1.0","Checked","Ya"]).sum()
            if n>0: found.append(lbl); counts.append(n)
    if not found: return None
    n=len(found); height=max(280,52+n*38); clr=color if isinstance(color,str) else (color[0] if color else _TEAL)
    fig=go.Figure(go.Bar(x=counts,y=found,orientation="h",marker_color=clr,text=counts,textposition="outside",textfont=dict(size=11)))
    fig.update_layout(**_bl(title,height),height=height,yaxis=dict(**{**AXIS_STYLE,"showgrid":False},categoryorder="total ascending",automargin=True),xaxis_title="Count")
    return fig

def get_rename_df(mapping,original_df,id_col=None):
    all_cols=original_df.columns.tolist(); show=([id_col] if id_col in all_cols else [])+[c for c in mapping if c in all_cols]
    final=({id_col:"Record ID"} if id_col else {}); final.update(mapping)
    return original_df[show].rename(columns=final)

def get_summary_table(df,mapping):
    _hi={"cr","dna_conc","hba1c","hb","egfr"}; rows=[]
    for col,label in mapping.items():
        if col not in df.columns: continue
        s=pd.to_numeric(df[col].astype(str).str.extract(r"(\d+)",expand=False),errors="coerce") if col=="age" else pd.to_numeric(df[col],errors="coerce")
        fmt=".2f" if col in _hi else ".1f"
        rows.append({"Clinical Parameter":label,"Average":f"{s.mean():{fmt}}" if pd.notna(s.mean()) else "—","Min":f"{s.min():{fmt}}" if pd.notna(s.min()) else "—","Max":f"{s.max():{fmt}}" if pd.notna(s.max()) else "—"})
    return pd.DataFrame(rows)

def safe_mean(df,col):
    if col not in df.columns: return None
    return pd.to_numeric(df[col],errors="coerce").mean()

def fmt(val,suffix=""): return f"{val:.1f}{suffix}" if pd.notna(val) and val is not None else "—"

def combine_labels(row,mapping_dict): return ", ".join(lbl for col,lbl in mapping_dict.items() if col in row and str(row[col]) in ("1","1.0","Checked")) or "N/A"

def create_bin_chart(df,col,title,color,bin_size=4):
    if col not in df.columns: return None
    series=pd.to_numeric(df[col],errors="coerce").dropna()
    if series.empty: return None
    start=int(np.floor(series.min()/bin_size)*bin_size); end=int(np.ceil(series.max()/bin_size)*bin_size)
    bins=np.arange(start,end+bin_size,bin_size); counts,edges=np.histogram(series,bins=bins)
    labels=[f"{int(edges[i])}-{int(edges[i+1])}" for i in range(len(edges)-1)]
    lnz=len(counts)-1
    while lnz>0 and counts[lnz]==0: lnz-=1
    counts=counts[:lnz+1]; labels=labels[:lnz+1]
    y_top=int(max(counts))+max(3,int(max(counts)*0.20)) if len(counts) else 1
    h=color.lstrip("#"); r_,g_,b_=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16)
    bar_colors=[color if c>0 else f"rgba({r_},{g_},{b_},0.35)" for c in counts]
    fig=go.Figure(go.Bar(x=labels,y=counts,text=[str(c) for c in counts],textposition="outside",textfont=dict(size=11,color="#3d5a3d"),marker_color=bar_colors,marker_line_width=0,cliponaxis=False))
    fig.update_layout(title=dict(text=title,x=0,xanchor="left",font=dict(size=13,color="#1a2b1a",family="Syne")),xaxis=dict(title="Range",tickangle=0,tickfont=dict(size=10),showgrid=False,showline=True,linecolor="#dde8dd",ticks="outside",ticklen=4,automargin=True),yaxis=dict(title="Count",tickfont=dict(size=10),showgrid=True,gridcolor="#eef3ee",range=[0,y_top],zeroline=False),margin=dict(t=48,b=48,l=44,r=20),height=360,plot_bgcolor="#ffffff",paper_bgcolor="#ffffff",bargap=0.15)
    return fig

def apply_chart_filters(df, filters):
    for col_name,val in (filters or {}).items():
        if col_name in df.columns:
            clean=re.sub(r"\s*\(\d+\)$","",str(val)).strip()
            df=df[df[col_name].astype(str)==clean]
    return df

def make_bar(x,y,color=_TEAL,title="",height=280,orientation="v",text=None):
    if orientation=="h":
        fig=go.Figure(go.Bar(x=y,y=x,orientation="h",marker_color=color,text=text or y,textposition="outside",textfont=dict(size=11)))
        fig.update_layout(**_bl(title,height),yaxis=dict(**{**AXIS_STYLE,"showgrid":False},categoryorder="total ascending",automargin=True),xaxis=dict(**AXIS_STYLE))
    else:
        fig=go.Figure(go.Bar(x=x,y=y,orientation="v",marker_color=color,text=text or y,textposition="outside",textfont=dict(size=11)))
        fig.update_layout(**_bl(title,height),xaxis=dict(**{**AXIS_STYLE,"showgrid":False}),yaxis=dict(**AXIS_STYLE))
    return fig

def make_donut(labels,values,colors=None,title="",height=280):
    fig=go.Figure(go.Pie(labels=labels,values=values,hole=0.46,marker_colors=colors or COLOR_CRU[:len(labels)],textinfo="percent",textfont=dict(size=11)))
    fig.update_layout(**_bl(title,height),legend=dict(orientation="v",font=dict(size=10),x=1.0,y=0.5,xanchor="left"))
    return fig

