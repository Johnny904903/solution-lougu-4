# CF33E Helper

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF33E

## 题目描述

令人难以置信，OhWord大学已经开始了考试期。更令人难以置信的是，Valera已经完成了所有考试。由于现在他很闲，他想为他的队友解决问题来赚钱。他列出了他可以帮助的科目列表 _list_ 。 Valera与他的 _n_ 位队友们进行了交谈后，得到了以下有关信息：他们每个人的考试科目，考试时间以及每个人准备为Valera的帮助支付的金额。

有了这些数据，Valera决定制定一个时间表，他根据这个时间表，为队友解决问题。毫无疑问，Valera无法不停地解决问题，因此他为自己找到了最佳的订单，并计划在整个考试期间坚持下去。 Valera为睡觉，早餐，午餐和晚餐分配了时间，剩下的时间他都可以工作。

显然，只有当这个科目在列表清单 _list_ 上时，Valera才能帮助他的队友学习。碰巧的是，每位学生各自问题的科目相同，Valera可以在 _t_ i的时间内解决 一个科目_list_ i的问题 。

此外，如果Valera开始解决某位队友的问题，他能睡眠或吃饭，但不能解决其他队友的问题。解决了这个问题后，Valera可以通过互联网立即将其发送给队友（**无时间差，等于Valera工作的最后一分钟**）。如果这个学生的考试还没有开始，他可以用它来成功通过考试，并向Valera支付承诺的金额。由于Valera没有多少时间，他要求你写一个程序，找到解决问题的顺序，为Valera带来最大的利润。

## 输入格式

第一行包含整数 _m，n，k_（m>=1,n<=100,1<=k<=30）列表 _list_ 上的科目数量，Valera队友的数量以及考试期限（以天为单位）

接下来 _m_ 行，是 _list_ 上的科目名list i(最多32个字符的非空字符串，都是小写字母) 输入保证两两互异

第 _m+2_ 行有 _m_ 个整数 _t_ i(1<=ti<=1000), 是Valera解决 _list_ 上第i个科目的一个问题的时间。

以下四行，是睡觉，早餐，午餐和晚餐的时间(互不重叠，在同一天内)，格式是H1:M1-H2:M2（00<=H1,H2<=23,00<=M1,M2<=59）

接下来 _n_ 行，是对学生的描述，依次是：他的学科 _s_ (最多32个字符的非空字符串，都是小写字母),考试日期 _d_ (1<=d<=30)（**用作他的索引**）,考试开始时间 _time_ (HH:MM，24小时制，输入保证合乎规定),总钱数 _c_ (0<=c<=10^6,整数)。

## 输出格式

在第一行输出Valera可以获得的最大收益。

第二行输出Valera要解决的问题数量p。

## 样例

### 样例输入 #1

```text
3 3 4
calculus
algebra
history
58 23 15
00:00-08:15
08:20-08:35
09:30-10:25
19:00-19:45
calculus 1 09:36 100
english 4 21:15 5000
history 1 19:50 50
```

### 样例输出 #1

```text
150
2
1 1 08:16 1 09:29
3 1 10:26 1 10:40
```

### 样例输入 #2

```text
2 2 1
matan
codeforces
1 2
00:00-08:00
09:00-09:00
12:00-12:00
18:00-18:00
codeforces 1 08:04 2
matan 1 08:02 1
```

### 样例输出 #2

```text
3
2
2 1 08:01 1 08:01
1 1 08:02 1 08:03
```

### 样例输入 #3

```text
2 2 1
matan
codeforces
2 2
00:00-08:00
09:00-09:00
12:00-12:00
18:00-18:00
codeforces 1 08:04 2
matan 1 08:03 1
```

### 样例输出 #3

```text
2
1
1 1 08:01 1 08:02
```

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：CF33E Helper

- 作者：jch123（UID 709433）
- 发布时间：2026-05-15 15:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wzw9x0ju

## 题意：
有一些任务可以完成，但是每天必须吃饭睡觉，求最大利润。
## 思路：
预处理 $t_{i,j}$ 代表从 $i$ 开始工作 $2^j$ 分钟后是啥时候，可以暴力预处理。有了这个就很好做了 $dp_{i,j}$ 代表考虑了 $i$ 个任务现在时间为 $j$ 获得的最大价值，转移是简单的，但是这题有方案数，还需要记录从哪里来，非常狗屎，细节很多。
## 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e4+10;
int a[N],vis[N],t[N][20],dp[105][N],fm[105][N];
struct node
{
    int p,t,w,id;
}b[N];
bool cmp(node x,node y){return x.t<y.t;}
map<string,int> mp;
void out(int t){printf("%d %02d:%02d ",t/1440+1,t%1440/60,t%60);}
void dfs(int i,int j,int ln)
{
    if(!i||!j||fm[i][j]==-1) 
    {
        cout<<ln<<'\n';
        return;
    }
    if(fm[i][j]==j) dfs(i-1,fm[i][j],ln);
    else
    {
        dfs(i-1,fm[i][j],ln+1);
        int l=t[fm[i][j]][0],r=j-1;
        cout<<b[i].id<<" ";
        out(l),out(r);
        cout<<'\n';
    }
}
signed main()
{
    int n,m,k;
    cin>>m>>n>>k;
    for(int i=1;i<=m;i++)
    {
        string s;
        cin>>s;
        mp[s]=i;
    }
    for(int i=1;i<=m;i++) cin>>a[i];
    for(int i=1;i<=4;i++)
    {
        int ax,ay,bx,by;
        scanf("%2d:%2d-%2d:%2d",&ax,&ay,&bx,&by);
        for(int j=0;j<k;j++)
            for(int x=ax*60+ay;x<=bx*60+by;x++)
                vis[j*1440+x]=1;
    }
    int ln=0,at=k*1440;
    for(int i=0;i<20;i++)
        t[at][i]=at-1;
    for(int i=at-1;i>=0;i--)
    {
        if(vis[i]) t[i][0]=t[i+1][0];
        else t[i][0]=i;
        for(int j=1;j<20;j++)
            t[i][j]=t[t[i][j-1]+1][j-1];
    }
    for(int i=1;i<=n;i++)
    {
        string s;
        cin>>s;
        int p,x,y,w;
        scanf("%d %2d:%2d %d",&p,&x,&y,&w);
        p--;
        if(!mp.count(s)) continue;
        b[++ln]={mp[s],p*1440+x*60+y,w,i};
    }
    n=ln;
    sort(b+1,b+1+n,cmp);
    memset(fm,-1,sizeof(fm));
    for(int i=1;i<=n;i++)
    {
        for(int j=0;j<=at;j++)
            if(dp[i][j]<dp[i-1][j]) dp[i][j]=dp[i-1][j],fm[i][j]=j;
        for(int j=0;j<at;j++)
        {
            int x=j-1;
            for(int k=0;k<20;k++)
                if(a[b[i].p]&(1<<k)) x=t[x+1][k];
            if(x<b[i].t&&dp[i-1][j]+b[i].w>dp[i][x+1]) 
                dp[i][x+1]=dp[i-1][j]+b[i].w,fm[i][x+1]=j;
        }
    }
    int ans=-1,st=0;
    for(int i=0;i<=at;i++)
        if(dp[n][i]>ans) ans=dp[n][i],st=i;
    cout<<ans<<'\n';
    dfs(n,st,0);
    return 0;
}
```

---

