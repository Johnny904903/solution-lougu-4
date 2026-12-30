# AT_abc426_g [ABC426G] Range Knapsack Query

- 难度：省选/NOI−（difficulty=6）
- 标签：分治, 背包 DP, 二区间合并（猫树分治）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc426_g

## 题目描述

有 $N$ 个物品，编号从 $1$ 到 $N$。第 $i$ 个物品的重量为 $W_i$，价值为 $V_i$。

你会得到 $Q$ 个查询，请按顺序处理它们。第 $j$ 个查询如下：

- 给定整数 $L_j, R_j, C_j\ (1\leq L_j\leq R_j\leq N)$。请你从物品 $L_j, L_j+1, \dots, R_j$ 中选择若干（可以为零）个物品，使得总重量不超过 $C_j$，求所能获得的最大总价值。

## 输入格式

输入按如下格式从标准输入读入：

> $N$  
> $W_1$ $V_1$  
> $W_2$ $V_2$  
> $\vdots$  
> $W_N$ $V_N$  
> $Q$  
> $L_1$ $R_1$ $C_1$  
> $L_2$ $R_2$ $C_2$  
> $\vdots$  
> $L_Q$ $R_Q$ $C_Q$

## 输出格式

输出共 $Q$ 行，第 $i$ 行（$1\leq i \leq Q$）输出第 $i$ 个查询的答案。

## 样例

### 样例输入 #1

```text
4
3 4
5 8
1 2
2 3
3
1 4 7
2 4 10
1 2 2
```

### 样例输出 #1

```text
11
13
0
```

### 样例输入 #2

```text
8
167 430302156
22 623690081
197 476190629
176 24979445
22 877914575
247 211047202
232 822804784
25 628894325
8
6 8 176
3 5 80
1 7 310
4 8 368
4 5 218
3 4 431
4 6 228
1 1 239
```

### 样例输出 #2

```text
628894325
877914575
2324409440
2329613684
902894020
501170074
902894020
430302156
```

## 提示

### 样例解释 1

对于第一个查询，在物品 $1,2,3,4$ 中，若选择物品 $2,4$，总重量为 $5+2=7$，不超过 $C_1=7$，总价值为 $8+3=11$，已达最大值。

对于第二个查询，若选择所有物品 $2,3,4$，总重量为 $5+1+2=8$，不超过 $C_2=10$，总价值为 $8+2+3=13$。

对于第三个查询，物品 $1,2$ 的重量都超过了 $C_3=2$，所以无法选择任何物品，最大总价值为 $0$。

### 数据范围

- $1\leq N \leq 2\times 10^4$
- $1\leq Q \leq 2\times 10^5$
- $1\leq W_i \leq 500$
- $1\leq V_i \leq 10^9$
- $1\leq L_j \leq R_j \leq N$
- $1\leq C_j \leq 500$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：Little_Fox_Fairy（UID 826774）
- 发布时间：2025-10-07 11:50
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/4gmhy6cm

你，对，这题可以回滚莫队，后面忘了。

静态区间查询，可以想到莫队。

注意到 01 背包是可以支持 $ O(V) $ 插入一个数的，但是不能支持删除，所以考虑回滚莫队。时间复杂度 $ O(n V \sqrt{m} ) $。

[Code](https://atcoder.jp/contests/abc426/submissions/69876968)

---

### 题解 2：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：guoguo160（UID 1128559）
- 发布时间：2025-10-08 21:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/u52bu01e

# AT_abc426_g [ABC426G] Range Knapsack Query

[link](https://www.luogu.com.cn/problem/AT_abc426_g)

## 正文

我们先抓关键词：

- 重量
- 价值
- 没有修改
- 区间

从最后一个关键词入手，很容易想到线段树。

但是，我们每次合并需要考虑空间从最小的可能值到最大的可能值所有的情况，每次的运算次数是 $500^2$，在线段树建树的时候，会合并 $n$ 次，时间复杂度爆炸。

这时，我们注意到倒数第二个条件。

或许我们不需要用支持修改的数据结构，甚至不需要数据结构。

我们可以把所有的询问离线下来。

这里，我们引出新的算法**分治**。

[很好的入门题目](https://www.luogu.com.cn/problem/P7883)

和线段树[例题](https://www.luogu.com.cn/problem/SP1716)一样，我们只需要考虑三种情况：

- 在分治中心左边的答案
- 在分治中心右边的答案
- 跨越分治中心的答案

完全在分治中心左边和右边的，可以递归进行操作。

跨越分治中心的答案我们在递归完成后进行操作。

操作的进行很简单，我们考虑一下，这一段答案一定是一段前缀和一段后缀拼成的。

可以结合图片理解一下：

![](https://raw.gitcode.com/guoguo160/PicUpload/raw/main/pic/temp_graph.png)

我们可以把背包理解成一个支持 $O(V)$ 合并的数据结构，其中 $V$ 是值域。

所以，我们可以处理出来左端点到中心，中心到右端点的背包，然后在遍历询问的时候，合并答案。

实现细节有点多，可以看代码，有详细注释。

时间复杂度 $O(NV \log N + QV)$，其中 $V$ 是值域。

## 代码

```cpp
#include <bits/stdc++.h>

#define int long long

#define PII pair<int,int>

#define mkp make_pair

#define getch getchar 

#define putch putchar

using namespace std;

inline int read() {
    int x = 0, posit = 1;
    char ch = getch();
    while (!isdigit(ch)) {
        if (ch == '-')
            posit = -1;
        ch = getch();
    }
    while (isdigit(ch)) {
        x = x * 10 + ch - '0';
        ch = getch();
    }
    return x * posit;
}

const int N = 2e4 + 10;
const int Q = 2e5 + 10;
const int V2 = 510, V = 500;

struct Node {
    int l, r, c;
    int id;
    Node() {
        l = r = c = 0;
        id = 0;
    }
};

int n, q;
int w[N], v[N];
vector<Node> vec;//把询问离线下来
int ans[Q]; //注意别开小了 
int f[N][V2], g[N][V2];//两个背包 

void readin() {
    n = read();
    for (int i = 1;i <= n;++i) {
        w[i] = read();// weight
        v[i] = read();// value
    }
    q = read();
    for (int i = 1;i <= q;++i) {
        Node tmp;
        tmp.l = read();
        tmp.r = read();
        tmp.c = read();
        tmp.id = i;//要记录一下是第几个，否则回答会错乱
        vec.push_back(tmp);//放进去
    }
}

void merge(int l, int r, vector<Node> tmp) {
    //tmp是当前的询问集合，[l,r]是要处理的区间
    if (l == r) {
        //注意边界条件 
        for (auto k : tmp) {
            if (k.c >= w[l]) {
                //能取到 
                ans[k.id] = v[l];
            }
            else {
                //取不到 
                ans[k.id] = 0;
            }
        }
        return;
    }
    int m = l + r >> 1;
    vector<Node> l_dp, r_dp, now_dp;
    //分成三个，左儿子，右儿子，现在要处理的
    for (auto k : tmp) {
        if (k.r <= m) {
            //全都在左儿子
            l_dp.push_back(k);
        }
        else if (k.l > m) {
            //全都在右儿子
            r_dp.push_back(k);
        }
        else {//跨过分治中心的答案
            now_dp.push_back(k);
        }
    }
    merge(l, m, l_dp);merge(m + 1, r, r_dp);
    for (int i = 0;i <= V;++i) {//注意初始化，因为一个背包可能被反复利用，但是不要全部初始化，会TLE
        f[m + 1][i] = 0;
        g[m][i] = 0;
    }
    for (int i = m;i >= l;--i) {
        //倒着处理，因为我们要的是后缀
        for (int j = 0;j <= V;++j) {
            if (j >= w[i]) {
                //可以买
                f[i][j] = max(f[i + 1][j], f[i + 1][j - w[i]] + v[i]);
            }
            else {
                //直接继承
                f[i][j] = f[i + 1][j];
            }
        }
    }
    //正着处理
    for (int i = m + 1;i <= r;++i) {
        //前缀
        for (int j = 0;j <= V;++j) {
            if (j >= w[i]) {
                //同理
                g[i][j] = max(g[i - 1][j], g[i - 1][j - w[i]] + v[i]);
            }
            else {
                g[i][j] = g[i - 1][j];
            }
        }
    }
    for (auto k : now_dp) {
        //直接在这里合并
        for (int i = 0;i <= k.c;++i) {
            //给左边多少，右边的就相应出来了
            ans[k.id] = max(ans[k.id], f[k.l][i] + g[k.r][k.c - i]);
        }
    }
}

void output() {
    for (int i = 1;i <= q;++i) {
        printf("%lld\n", ans[i]);
    }
}

signed main() {
    readin();
    merge(1, n, vec);
    output();
    return 0;
}
```

---

### 题解 3：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：xuanfeng101（UID 1390034）
- 发布时间：2025-10-07 22:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/5gp47gq2

## 前言
~~G 题是又原（[P6240](https://www.luogu.com.cn/problem/P6240)）又板（猫树分治）~~。
## 题解
首先不难将本题转化为一个背包问题，只不过每次需要**求一个区间的背包问题**。我们发现每次做一遍背包最坏为 $O(QNV)$ 肯定不优，于是我们发现背包是可以**合并**的。因为我们可以分别预处理两个背包，合并只需要 $O(V)$ 的时间，利用这个性质，我们可以考虑**分治地**来做这个事情，也就是每次处理**区间中点**所覆盖的询问，其他询问分治的去完成，每次只需要预处理区间**中点两侧**的背包，然后再查询每个经过这个中点的询问即可，而这样的话层高只有 $O(\log N)$。
## 时间复杂度
$O(NV\log N)$
## Code
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e4 + 10, M = 510, S = 2e5 + 10;
int n, m;
int w[N], v[N], ans[S];
int f[N][M], g[N][M];
struct Q
{
    int l, r, c;
}q[S];

void solve(int l, int r, vector<int> vec)
{
    vector<int> q1, q2;
    int mid = (l + r) >> 1;
    
    for (int i = l - 1; i <= r + 1; i ++ )
        for (int j = 0; j < M; j ++ )
            f[i][j] = g[i][j] = 0;
    
    for (int i = mid; i >= l; i -- ) 
        for (int j = 0; j < M; j ++ )
        {
            f[i][j] = f[i + 1][j];
            if (w[i] <= j) f[i][j] = max(f[i][j], f[i + 1][j - w[i]] + v[i]);
        }
            
    for (int i = mid + 1; i <= r; i ++ ) 
        for (int j = 0; j < M; j ++ )
        {
            g[i][j] = g[i - 1][j];
            if (w[i] <= j) g[i][j] = max(g[i][j], g[i - 1][j - w[i]] + v[i]);
        }         
        
    for (auto t : vec) 
    {
        if (q[t].r < mid) q1.push_back(t);
        else if (q[t].l > mid) q2.push_back(t);
        else for (int i = 0; i <= q[t].c; i ++ ) ans[t] = max(ans[t], f[q[t].l][i] + g[q[t].r][q[t].c - i]);  
    }
    
    if (l == r) return;
    solve(l, mid, q1), solve(mid + 1, r, q2);
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    
    
    cin >> n;
    for (int i = 1; i <= n; i ++ ) cin >> w[i] >> v[i];
    cin >> m;
    vector<int> vec;
    for (int i = 1; i <= m; i ++ ) cin >> q[i].l >> q[i].r >> q[i].c, vec.push_back(i);
    
    solve(1, n, vec);
    
    for (int i = 1; i <= m; i ++ ) cout << ans[i] << endl;
    
    return 0;
}

```

---

### 题解 4：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：_endl_（UID 1010667）
- 发布时间：2026-11-03 14:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pwh1kw7d

猫树分治，我们到当前分治区间处理跨中点的查询，设 $f_{i,j}$ 表示当前分治区间从 $j$ 到中点这段，背包容量为 $i$ 的最大价值，这个正常 01 背包转移就行。

查询的话枚举左边背包容量和右边背包容量，两边拼起来即可。

### Code.

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define main(x) MiAn();int mIaN();main(){ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);int t=1;if(strlen(#x))cin>>t;while(t--)mIaN();cerr<<"Time: "<<1.0*clock()/CLOCKS_PER_SEC<<"s\n";}int mIaN()
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define mem(a,b) memset((a),(b),sizeof(a))
#define all(x) (x).begin(),(x).end()
#define abs_(x) ((x)<0?-(x):(x))
#define sz(x) ((int)(x).size())
#define ull unsigned long long
#define pb push_back
#define fi first
#define se second
int n,q;
int v[20005];
int w[20005];
int ans[200005];
vector<int>qwq;
struct Query{int l,r,c,id;}qry[200005];
namespace CatTree{
    int f[505][20005];
    void solve(int L,int R,vector<int>qrys){
        if(qrys.empty()) return;
        if(L==R){rep(i,0,500){f[i][L]=(i>=v[L]?w[L]:0);}for(int i:qrys){ans[i]=f[qry[i].c][L];}return;}
        vector<int>ql;
        vector<int>now;
        vector<int>qr;
        int mid=L+R>>1;
        for(int i:qrys){
            auto [l,r,c,id]=qry[i];
            if(r<=mid) ql.pb(i);
            else if(mid<l) qr.pb(i);
            else now.pb(i);
        }
        if(!now.empty()){
            rep(i,0,500) f[i][mid]=(i>=v[mid]?w[mid]:0);
            per(i,mid-1,L){
                rep(j,0,500){
                    f[j][i]=f[j][i+1];
                    if(j>=v[i]) f[j][i]=max(f[j][i],f[j-v[i]][i+1]+w[i]);
                }
            }
            rep(j,0,500) f[j][mid+1]=(j>=v[mid+1]?w[mid+1]:0);
            rep(i,mid+2,R){
                rep(j,0,500){
                    f[j][i]=f[j][i-1];
                    if(j>=v[i]) f[j][i]=max(f[j][i],f[j-v[i]][i-1]+w[i]);
                }
            }
            rep(i,0,sz(now)-1){
                auto [l,r,c,id]=qry[now[i]];
                rep(j,0,c) ans[id]=max(ans[id],f[j][l]+f[c-j][r]);
            }
        }
        solve(L,mid,ql);
        solve(mid+1,R,qr);
    }
}
int main(){
    cin>>n;
    rep(i,1,n) cin>>v[i]>>w[i];
    cin>>q;
    rep(i,1,q){int l,r,c;cin>>l>>r>>c;qry[i]={l,r,c,i};qwq.pb(i);}
    CatTree::solve(1,n,qwq);
    rep(i,1,q) cout<<ans[i]<<"\n";
    return 0;
}
```

---

### 题解 5：AT_abc426_g [ABC426G] Range Knapsack Query 题解

- 作者：chenzhiyv（UID 594318）
- 发布时间：2025-10-10 20:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xj49grtm

## AT\_abc426\_g \[ABC426G] Range Knapsack Query 题解

## 解法

这道题求区间 01 背包的值，01 背包的值可以预处理，考虑分块。

设 $f_{i,j}$ 表示第 $i$ 个块到正在枚举的物品，容量不超过 $j$ 的 01 背包价值，$g_{i,j}$ 表示第 $i$ 个物品到现在正在枚举的物品，容量不超过 $j$ 的价值。注意 $g$ 数组每次只处理一个块内的值。查询就是将两个数组合并，即 $f_{bel_i,j}+g_{i,v-j}$。

## 代码

```cpp
#include<bits/stdc++.h>
namespace fast_IO {
#define IOSIZE 1000000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
#define endl '\n'
} using namespace fast_IO;
using namespace std;
#define int long long
const int N=2e4+10,M=2e5+10,len=150;
int n,m;
int w[N],v[N];
int ans[M];
int f[140][510],g[N][510];//f[i][j]第i个块到目前这个物品，容量不超过j的最大价值
//g[i][j]表示第i个物品到目前这个物品，容量不超过j的最大价值
int L[140],R[140],id[N];
struct que
{
	int id,l,c;
	que(int id=0,int l=0,int c=0) : id(id),l(l),c(c) {}
};
vector<que> q[N];
void add(int a[][510],int l,int r,int id)//将新物品加入整块/散块中
{
	for(int i=l;i<=r;i++)
		for(int j=500;j>=w[id];j--)
			a[i][j]=max(a[i][j],a[i][j-w[id]]+v[id]);
}
int query(int x,int y,int v)
{
	int res=0;
	for(int i=0;i<=v;i++)
		res=max(res,f[x][i]+g[y][v-i]);
	return res;
}
signed main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
		id[i]=(i-1)/len+1;
	for(int i=1;i<=id[n];i++)
		L[i]=(i-1)*len+1,R[i]=i*len;;
	R[id[n]]=n;
	for(int i=1;i<=n;i++)
		cin>>w[i]>>v[i];
	cin>>m;
	for(int i=1,l,r,c;i<=m;i++)
	{
		cin>>l>>r>>c;
		q[r].emplace_back(que(i,l,c));
	}
	for(int i=1;i<=n;i++)
	{
		add(f,1,id[i]-1,i);
		add(g,L[id[i]],i,i);
		for(auto j:q[i])
			ans[j.id]=query(id[j.l],j.l,j.c);
	}
	for(int i=1;i<=m;i++)
		cout<<ans[i]<<endl;
	return 0;
}
```

---

### 题解 6：AT_abc426_g [ABC426G] Range Knapsack Query 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2025-10-05 08:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ibixdplq

# AT_abc426_g [ABC426G] Range Knapsack Query 题解

[题目传送门]()。

笑点解析：这个题原题 P6240 在我任务计划第一个，但是我先前只交了一份暴力 $60$ 分代码。

## 题意

多次询问，求一个区间拿出来做 01 背包。

## 思路

发现在线很困难，直接线段树合并 tag 的复杂度会爆掉。

考虑离线，考虑分治。

每次处理跨过 $mid$ 的询问。
设 $f_{i,j}$ 表示 $[i,mid]$ 的 01 背包数组，$g_{i,j}$ 表示 $[mid+1,i]$ 的 01 背包数组。这个可以直接求出来。

考虑合并答案，枚举左边用多少右边用多少即可。

~~可能需要维护 01 背包数组在第二维的前缀 $\max$，也可能不用吧，反正我写了。~~

时间复杂度是 $O(qt+nt\log n)$，其中 $t=500$。

## 赛后 AC 代码

注意开 `long long`。

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
int in()
{
	int k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x<10)putchar(x+'0');
	else out(x/10),putchar(x%10+'0');
}
const int N=2e4+10,V=500,M=2e5+10;
int n,m,h[N],w[N],ans[M];
struct que{int l,r,t,id;};
int f[N][V+10],g[N][V+10];
void solve(int l,int r,vector<que>q)
{
	if(q.empty())return;
	if(l==r){for(auto a:q)ans[a.id]=(a.t>=h[l]?w[l]:0);return;}
	int mid=(l+r)>>1;
	vector<que>q1,q2,qq;
	for(auto a:q)
		if(a.r<=mid)q1.push_back(a);
		else if(a.l>mid)q2.push_back(a);
		else qq.push_back(a);
	solve(l,mid,q1),solve(mid+1,r,q2);
	for(int i=l;i<=r;i++)for(int j=0;j<=V;j++)f[i][j]=g[i][j]=0;
	for(int i=mid;i>=l;i--)
	{
		for(int j=0;j<=V;j++)f[i][j]=f[i+1][j];
		for(int j=V-h[i];j>=0;j--)f[i][j+h[i]]=max(f[i][j+h[i]],f[i][j]+w[i]);
	}
	for(int i=mid+1;i<=r;i++)
	{
		for(int j=0;j<=V;j++)g[i][j]=g[i-1][j];
		for(int j=V-h[i];j>=0;j--)g[i][j+h[i]]=max(g[i][j+h[i]],g[i][j]+w[i]);
	}
	for(int i=l;i<=mid;i++)for(int j=1;j<=V;j++)f[i][j]=max(f[i][j],f[i][j-1]);
	for(int i=mid+1;i<=r;i++)for(int j=1;j<=V;j++)g[i][j]=max(g[i][j],g[i][j-1]);
	for(auto a:qq)
		for(int i=0;i<=a.t;i++)ans[a.id]=max(ans[a.id],f[a.l][i]+g[a.r][a.t-i]);
}
signed main()
{
	n=in();
	for(int i=1;i<=n;i++)h[i]=in(),w[i]=in();
	m=in();vector<que>q;
	for(int i=1;i<=m;i++)
	{
		int l=in(),r=in(),t=in();
		q.push_back({l,r,t,i});
	}
	solve(1,n,q);
	for(int i=1;i<=m;i++)out(ans[i]),putchar('\n');
	return 0;
}
```

---

### 题解 7：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：璃纸鸢（UID 785713）
- 发布时间：2025-10-27 11:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/837hg4ol

## AT_abc426_g [ABC426G] Range Knapsack Query

> 区间 01 背包。

首先观察到对于不交的候选物品我们可以 $O(c^2)$ 的将两个背包合并（$c$ 为背包容量）：

$$f_{A \cup B}(c) = \max_{i = 0}^{c}{f_A(i) + f_B(c - i)}$$

因为我们只需要容量为 $c$ 的背包所以可以 $O(c)$ 转移。

考虑分治，将下标 $[1,n]$ 递归分治，我们将分治节点 $[L, R]$ 的询问分为三种（$mid$ 为分治区间中点）：

1. 包含于 $[l, mid]$ 的询问。
2. 包含于 $[mid + 1, r]$ 的询问。
3. 跨过 $mid$ 的询问。

我们考虑如何计算跨过区间中点的询问，设跨过区间中点的询问中最小的左端点为 $mnl$，最大的右端点为 $mxr$，最大的背包容量为 $mxc$。我们只需要跑一个 $[mnl, mid]$ 和 $[mid + 1, mxr]$ 的容量为 $mxc$ 的 01 背包。最后每个背包 $O(c)$ 合并即可。

::::info[AC 代码]

```cpp
#include<bits/stdc++.h>

using namespace std;

template <typename T> inline T read();
template <typename T> inline void write(T x);

const int N = 4e4 + 5;
const int M = 2e5 + 5;

struct Query{int l, r, c, id;}query[M];

int n, q;
int w[N], v[N];
long long ans[M];

inline void solve(int L, int R, vector<int> &qs) {
    if (qs.empty()) return;
    if (L == R) {
        for (int id : qs) {
            auto &[l, r, c, idx] = query[id];
            ans[idx] = c >= w[L] ? v[L] : 0;
        }
        return;
    }
    int mid = (L + R) >> 1;
    vector<int> vl, vr, vm;
    vl.reserve((int)qs.size()); vr.reserve((int)qs.size()); vm.reserve((int)qs.size());
    int mnl = 0x3f3f3f3f, mxr = -1, mxc = -1;
    for (int &id : qs) {
        auto &[l, r, c, idx] = query[id];
        if (r <= mid) vl.emplace_back(id);
        else if (l > mid) vr.emplace_back(id);
        else {
            vm.emplace_back(id);
            mnl = min(mnl, l); mxr = max(mxr, r); mxc = max(mxc, c);
        }
    }
    if (!vm.empty()) {
        vector<vector<long long>> dpl(mid - mnl + 2, vector<long long> (mxc + 10, 0));
        vector<vector<long long>> dpr(mxr - mid + 1, vector<long long> (mxc + 10, 0));
        for (int i = mid; i >= mnl; i--) 
            for (int j = mxc; j >= 0; j--) 
                dpl[i - mnl][j] = max(dpl[i + 1 - mnl][j], (w[i] <= j ? dpl[i + 1 - mnl][j - w[i]] + v[i] : dpl[i + 1 - mnl][j]));
        for (int i = mid + 1; i <= mxr; i++)
            for (int j = mxc; j >= 0; j--)
                dpr[i - mid][j] = max(dpr[i - 1 - mid][j], (w[i] <= j ? dpr[i - 1 - mid][j - w[i]] + v[i] : dpr[i - 1 - mid][j]));
        for (int &id : vm) {
            auto &[l, r, c, idx] = query[id];
            for (int i = 0; i <= c; i++) ans[idx] = max(ans[idx], dpl[l - mnl][i] + dpr[r - mid][c - i]);
        }
        vm.clear(); dpl.clear(); dpr.clear();
    }
    solve(L, mid, vl); solve(mid + 1, R, vr);
    vl.clear(); vr.clear();
}

int main() {
    n = read<int>(); q = read<int>();
    for (int i = 1; i <= n; i++) w[i] = read<int>();
    for (int i = 1; i <= n; i++) v[i] = read<int>();
    vector<int> qs; qs.reserve(q);
    for (int i = 1; i <= q; i++) {
        int l = read<int>(), r = read<int>(), c = read<int>();
        qs.emplace_back(i); query[i] = {l, r, c, i};
    }
    solve(1, n, qs);
    for (int i = 1; i <= q; i++) write(ans[i]), putchar('\n');
    return 0;
}

template <typename T> inline T read() {
    T x = 0; bool f = 1;
    char c = getchar();
    while (c < '0' || c > '9') {if (c == '-') f = 0; c = getchar();}
    while (c >= '0' && c <= '9') x = (x << 1) + (x << 3) + (c ^ 48), c = getchar();
    return f ? x : -x;
}

template <typename T> inline void write(T x) {
    if (x < 0) x = -x, putchar('-');
    if (x > 9) write(x / 10);
    putchar(x % 10 + 48);
}
```

::::

---

### 题解 8：abc426g || [ABC426G] Range Knapsack Query

- 作者：AnllAn（UID 556545）
- 发布时间：2025-10-10 08:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k9vh9bsh

猫树模板题。

## 思路
直接暴力去做背包是 $O(ntq)$ 的，这个很不优，我们考虑有没有什么办法可以让它们串联到一起。

发现合并背包是 $O(t^2)$ 的，但如果只算单容积，那就是 $O(t)$ 的。这启示着我们去用些什么办法将每个区间都通过合并两个背包的方式求出。

猫树的思想就是将每个线段树节点都分为两段：$[l,mid]$ 和 $(mid,r]$。将前者从后往前处理，后者从前往后处理，我们就可以快速求到所有跨过 $mid$ 的区间的值。

套用到这道题上，对于所有跨过 $mid$ 的询问 $[L,R]$，我们可以通过上述做法，得到一个前缀背包和后缀背包。这之后剥离出 $[L,mid]$ 和 $(mid,R]$ 这两个背包，然后将它们合并。

注意形如 $[i,i]$ 这样的区间，它不必进行两个背包的合并。

## 代码
```cpp
#include<vector>
#include<iostream>
#define lc p<<1
#define rc p<<1|1
#define int long long 
#define mid (tr[p].l+tr[p].r)/2
using namespace std;
const int N=2e4+5,M=505,Q=2e5+5;
struct QQ{int l,r,x,id;}que[Q];
struct Tr{int l,r;vector<int> num;}tr[N*4];
int n,q,H[N],W[N],anu[Q],dp[N][M];
void build(int l,int r,int p){
	tr[p]={l,r};if(l==r) return;
	build(l,mid,lc);build(mid+1,r,rc);
}
void add(int l,int r,int id,int p){
	if(l<=mid&&mid<r){
		tr[p].num.push_back(id);
		return;
	}
	if(tr[p].l==tr[p].r){
		tr[p].num.push_back(id);
		return;
	}
	if(r<=mid) add(l,r,id,lc);
	else add(l,r,id,rc);
}
void solve(int p){
	if(!tr[p].num.size()) goto awa;
	for(int i=mid;i>=tr[p].l;i--){
		for(int j=500;j>=0;j--) dp[i][j]=0;
		for(int j=500;j>=H[i];j--){
			if(i==mid) dp[i][j]=W[i];
			else dp[i][j]=max(dp[i+1][j],dp[i+1][j-H[i]]+W[i]);
		}
		if(i!=mid) for(int j=H[i]-1;j>=0;j--) dp[i][j]=dp[i+1][j];
	}
	for(int i=mid+1;i<=tr[p].r;i++){
		for(int j=500;j>=0;j--) dp[i][j]=0;
		for(int j=500;j>=H[i];j--){
			if(i==mid+1) dp[i][j]=W[i];
			else dp[i][j]=max(dp[i-1][j],dp[i-1][j-H[i]]+W[i]);
		}
		if(i!=mid+1) for(int j=H[i]-1;j>=0;j--) dp[i][j]=dp[i-1][j];
	}
	for(auto a:tr[p].num){
		int l=que[a].l,r=que[a].r,x=que[a].x,id=que[a].id;
		for(int i=0;i<=x;i++){
			if(l==r) anu[id]=max(anu[id],dp[l][i]);
			else anu[id]=max(anu[id],dp[l][i]+dp[r][x-i]);
		}
	}
	awa:
		if(tr[p].l!=tr[p].r) solve(lc),solve(rc);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;int l,r,x;build(1,n,1);
	for(int i=1;i<=n;i++) cin>>H[i]>>W[i];
	cin>>q;
	for(int i=1;i<=q;i++){
		cin>>l>>r>>x;que[i]={l,r,x,i};
		add(l,r,i,1);
	}
	solve(1);
	for(int i=1;i<=q;i++) cout<<anu[i]<<endl;
	return 0;
}
```

---

### 题解 9：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-10-02 11:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ua26dh48

学习了猫树分治，写篇题解记录一下。

我是从 [P6240](https://www.luogu.com.cn/problem/P6240) 过来的。

首先都知道 01 背包相当于 $(\min,+)$ 卷积，是可以 $O(V)$ 合并的。因此可以猫树分治维护。

具体地说，就是预处理每个区间中点向左的后缀信息、向右的前缀信息，在本题就是跑 01 背包。如果有正好跨这个区间中点的查询就 $O(V)$ 回答这个询问。不跨中点的查询就继续递归。

时间复杂度 $O(Vn \log n+Vm)$。空间线性。

[Submission](https://atcoder.jp/contests/abc426/submissions/79668215)

---

### 题解 10：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：NyaingCBC（UID 581015）
- 发布时间：2026-09-08 20:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/duz1qesx

## 思路分析

是猫树分治喵。

考虑这里的背包是一个什么样的信息：

支持 $O(V)$ 插入一个物品。不支持删除。

那么，我们会想要使用一些不支持删除的，并且看起来可能需要处理大量信息的，但是查询非常快的数据结构。

考虑到如果只求单点的值，我们可以 $O(V)$ 合并两个背包，因此不难想到猫树分治。

具体来说，我们考虑将询问 $l\neq r$ 标记到猫树上，这样做是 $O(1)$ 的。

所有询问都标记完了之后，我们扫描一遍整棵树。如果区间 $[l,r]$ 的节点上有询问，那么我们处理出 $[l,mid]$ 的后缀背包和 $[mid+1,r]$ 的前缀背包。

查询的时候，直接取出来 $l$ 对应的后缀背包和 $r$ 对应的前缀背包即可。

因此总的时间复杂度是 $O(nV\log n+mV)$，足以通过此题。参考代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,s[32768],v[32768],ans[200005],dp[32768][505];
struct cat_tree{
	struct que{ int l,r,v,id; };
	vector<que>q[16][32768];
	inline void ins(int l,int r,int v,int id){
		int d=__lg(l^r)+1,cd=l>>d;
		q[d][cd].push_back({l,r,v,id});
	}
	inline void solve(int l,int r,int id,int d){
		if(l==r||l>n) return;
		int mid=l+r>>1;
		solve(l,mid,id<<1,d-1);
		solve(mid+1,r,id<<1|1,d-1);
		if(!q[d][id].size()) return;
		memset(dp[mid],0xcf,sizeof dp[0]);
		memset(dp[mid+1],0xcf,sizeof dp[0]);
		dp[mid][0]=0; dp[mid][s[mid]]=v[mid];
		dp[mid+1][0]=0; dp[mid+1][s[mid+1]]=v[mid+1];
		for(int i=mid-1;i>=l;i--){
			memcpy(dp[i],dp[i+1],sizeof dp[0]);
			for(int j=500;j>=s[i];--j)
				dp[i][j]=max(dp[i][j],dp[i][j-s[i]]+v[i]);
		}
		for(int i=mid+2;i<=r;++i){
			memcpy(dp[i],dp[i-1],sizeof dp[0]);
			for(int j=500;j>=s[i];--j)
				dp[i][j]=max(dp[i][j],dp[i][j-s[i]]+v[i]);
		}
		for(const auto&v:q[d][id]){
			for(int j=0,mx=0;j<=v.v;++j)
				mx=max(mx,dp[v.l][j]),
				ans[v.id]=max(ans[v.id],mx+dp[v.r][v.v-j]);
		}
	}
}cat;
signed main(){
	ios::sync_with_stdio(0); cin>>n;
	for(int i=0;i!=n;++i) cin>>s[i]>>v[i];
	cin>>m;
	for(int i=1,l,r,v;i<=m;++i)
		if(cin>>l>>r>>v,l--,r--,l==r)
			ans[i]=(v>=s[l]?::v[l]:0);
		else cat.ins(l,r,v,i);
	cat.solve(0,32767,0,15);
	for(int i=1;i<=m;++i) cout<<ans[i]<<endl;
}
```

---

### 题解 11：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：Folk（UID 1222554）
- 发布时间：2025-10-17 07:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z7nmma36

考虑背包实际上是一种运算。

它具有可加性，我们可以处理出来前缀和后缀信息，然后拼起来得到答案。

考虑进行分治，并把询问挂到分治区间上去。

设当前分治的区间为 $[l, r]$，中点为 $mid$，则我们只考虑跨过 $mid$ 的区间的答案。剩下的区间递归到小区间里解决。

对于当前中点 $mid$：

* 我们设 $f_{i, j}$ 表示只考虑$[i, mid]$ 这段区间，背包容量为 $j$ 时的最大价值。
* 现在维护出了前缀的信息，还缺少后缀的信息。那么同理，$g_{i, j}$ 表示考虑了 $[mid + 1, i]$ 这段区间，背包容量为 $j$ 时的最大价值。

然后由于背包容量为 $j$ 的答案一定包含为 $k \ (k < j)$ 的答案，所以还要：

$$f_{i, j} = \max\{f_{i + 1, j}\}
\\
g_{i, j} = \max\{g_{i - 1, j}\}$$

然后考虑处理答案，那我们就枚举左边选了 $x$，右边选的就是 $c - x$，把背包的答案拼起来即可。

时间复杂度 $O(nm\log n  + q\log n + qm)$，$m$ 为背包大小。

## Code
```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 2e4 + 10, inf = 1e18;

int n, m, w[N], v[N], ans[1000000], f[N][505], g[N][505];
struct qry { int l, r, w, id; };

void solve(int l, int r, vector<qry> q)
{
    if (l == r) {
        for (auto t : q) {
            int x = t.w, id = t.id;
            ans[id] = (x >= w[l] ? v[l] : 0);
        }
        return;
    }
    int mid = (l + r) / 2;
    vector<qry> q1, q2, q3;
    for (auto v : q) {
        if (v.l > mid) q3.push_back(v);
        else if (v.r <= mid) q1.push_back(v);
        else q2.push_back(v);
    }
    for (int i = mid + 1; i >= l; i--) for (int j = 0; j <= 500; j++) f[i][j] = -inf;
    for (int i = mid; i <= r; i++) for (int j = 0; j <= 500; j++) g[i][j] = -inf;
    f[mid + 1][0] = 0;
    for (int i = mid; i >= l; i--) {
        for (int j = 0; j <= 500; j++) {
            f[i][j] = f[i + 1][j];
            if (j >= w[i]) f[i][j] = max(f[i][j], f[i + 1][j - w[i]] + v[i]);
        }
        for (int j = 1; j <= 500; j++) f[i][j] = max(f[i][j], f[i][j - 1]);
    }
    g[mid][0] = 0;
    for (int i = mid + 1; i <= r; i++) {
        for (int j = 0; j <= 500; j++) {
            g[i][j] = g[i - 1][j];
            if (j >= w[i]) g[i][j] = max(g[i][j], g[i - 1][j - w[i]] + v[i]);
        }
        for (int j = 1; j <= 500; j++) g[i][j] = max(g[i][j - 1], g[i][j]);
    }
    for (auto t : q2) {
        for (int i = 0; i <= t.w; i++) ans[t.id] = max(ans[t.id], f[t.l][i] + g[t.r][t.w - i]);
    }
    solve(l, mid, q1), solve(mid + 1, r, q3);
}

signed main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> w[i] >> v[i];
    cin >> m;
    vector<qry> q;
    for (int i = 1; i <= m; i++) {
        int l, r, w; cin >> l >> r >> w;
        q.push_back({l, r, w, i});
    }
    solve(1, n, q);
    for (int i = 1; i <= m; i++) cout << ans[i] << "\n";
    return 0;
}
```

---

### 题解 12：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：Debug618（UID 558147）
- 发布时间：2025-10-14 00:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bgtug4zd

## 思路

**注：题目中所有大写变量在本文中都是小写。**

首先有一些暴力想法，即预处理每个区间的背包或者对于每个询问暴力算背包，但显然都会炸。

我们考虑一个类似线段树的做法。即按照类似于线段树的做法，用整个区间建一棵树。对于每个非叶子节点，显然都有两个儿子节点。这时我们把询问拆成两部分：如果某个询问完全被某个儿子代表的区间包含，那么就丢给儿子处理；否则，这个询问的区间肯定会被当前节点表示的区间中点分割成两部分。细想会发现，这两部分一定是由左儿子区间的某个后缀和右儿子区间的某个前缀组成的。于是可以分别处理出左儿子后缀和右儿子前缀的背包，然后拼成询问的区间，这样就可以回答每个询问了。

于是直接搜一遍，顺便处理出每个询问的答案即可。

我们再来讨论一下时间复杂度。首先，这棵树每次长度减半，所以深度 $\log n$，然后每层都会覆盖整个 $[1, n]$ 的区间，每层还要处理这个区间的背包，所以对于每层的复杂度 $cn$ ($c = \max c_i$)，那么总时间复杂度 $O(cn\log n)$，可以过。

老师讲的时候说是类似于 CDQ 分治的思想，但看其他 tj 说这是猫树分治板子，涨芝士了。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std; 

vector<int> w, v; 
vector<long long> ans; 
vector<tuple<int, int, int>> qs; 
vector<vector<long long>> dpl, dpr; 

void dfs (vector<int> a, int l, int r) {
	if (l == r) { // 如果当前是叶子结点就直接计算答案
		for (int i : a) ans[i] = get<2>(qs[i]) >= w[l] ? v[l] : 0; 
		return; 
	}
	int mid = l + r >> 1, mx = 0; 
	for (int i : a) if (get<0>(qs[i]) <= mid && get<1>(qs[i]) > mid) mx = max(mx, get<2>(qs[i])); 
	for (int i = 0; i <= mx; i++) dpl[mid + 1][i] = dpr[mid][i] = 0; // 初始化
	for (int i = mid; i >= l; i--) { // 第一个背包，即左儿子区间的后缀背包
		for (int j = 0; j <= mx; j++) {
			if (j < w[i]) dpl[i][j] = dpl[i + 1][j]; 
			else dpl[i][j] = max(dpl[i + 1][j], dpl[i + 1][j - w[i]] + v[i]); 
		}
	}
	for (int i = mid + 1; i <= r; i++) { // 第二个背包，即右儿子区间的前缀背包
		for (int j = 0; j <= mx; j++) {
			if (j < w[i]) dpr[i][j] = dpr[i - 1][j]; 
			else dpr[i][j] = max(dpr[i - 1][j], dpr[i - 1][j - w[i]] + v[i]); 
		}
	}
	vector<int> ls, rs; 
	for (int i : a) {
		auto [ql, qr, c] = qs[i]; 
		if (qr <= mid) ls.emplace_back(i); // 如果询问在左边就丢给左儿子处理
		else if (ql > mid) rs.emplace_back(i); // 如果询问在右边就丢给左儿子处理
		else for (int j = 0; j <= c; j++) ans[i] = max(ans[i], dpl[ql][j] + dpr[qr][c - j]); // 否则就是跨过当前区间中点的，通过合并两个背包来算答案
	}
	if (!ls.empty()) dfs(ls, l, mid); 
	if (!rs.empty()) dfs(rs, mid + 1, r); 
}

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int n, q; 
	cin >> n; 
	w.resize(n + 5); 
	v.resize(n + 5); 
	for (int i = 1; i <= n; i++) cin >> w[i] >> v[i]; 
	cin >> q; 
	qs.resize(q + 5); 
	ans.resize(q + 5); 
	vector<int> a; 
	int mx = 0; 
	for (int i = 1; i <= q; i++) {
		cin >> get<0>(qs[i]) >> get<1>(qs[i]) >> get<2>(qs[i]); 
		mx = max(mx, get<2>(qs[i])); 
		a.emplace_back(i); 
	}
	dpl.resize(n + 5, vector<long long>(mx + 5)); 
	dpr.resize(n + 5, vector<long long>(mx + 5)); 
	dfs(a, 1, n); 
	for (int i = 1; i <= q; i++) cout << ans[i] << '\n'; 
	return 0; 
}

```

---

### 题解 13：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：luckyclover（UID 918984）
- 发布时间：2025-10-04 22:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2ougb89q

赛时思路：

对于单次询问，显然可以直接做 01-背包，时复 $O(QNC)$。用线段树预处理 dp 数组，时复为 $O(NC^2+QC^2\log N)$，无法通过。发现合并两个 dp 数组是 $O(C^2)$ 的，但对于某个特定的体积合并则是 $O(C)$。又有 $N<Q$，用猫树，时复 $O(NC\log N+QC)$，空间 $O(NC\log N)$，会爆空间。

发现上面会爆空间是因为我们要完整的建一棵树。但实际上每次询问在猫树上被分割的区间是确定的，而线段树建树自然地是一个分治的过程。于是想到可以把询问离线下来，在猫树建树时递归处理。

具体来说，设目前递归到的线段树结点端点为 $L,R$，中点 $m=\lfloor\frac{L+R}2\rfloor$，需要处理的询问下标集合为 $S$。对于询问 $i\in S$，若其被左子树 $\left[L,m\right]$ 或右子树 $\left[m+1,R\right]$ 完全包含，则递归处理。否则其跨越了中点。仿照猫树处理出以中点 $m$ 为分割点的前缀 dp 数组 $p_i$ 和后缀 dp 数组 $s_i$。则询问 $i$ 所对应的真实 dp 数组就是把 $p_{l_i}$ 和 $s_{r_i}$ 合并。直接 $O(C)$ 做就可以了。

时间复杂度与猫树相同，为 $O(NC\log N+QC)$，空间复杂度为 $O(NC+Q\log N)$。

[Submission](https://atcoder.jp/contests/abc426/submissions/69874651)

---

### 题解 14：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：MonKeySort_ZYczc（UID 1524111）
- 发布时间：2025-10-08 18:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x1ldlgim

回滚莫队卡常一晚上艹过了，开心捏。   
## 思路流程
询问区间 01 背包，可离线。  
不会线段树（猫树）分治，想到了回滚莫队。  
反正 2s 然后 $n$ 又不大，试试？  
~~这次正好是我第一次写回滚莫队。~~   
然后赛时因为汤人错误（理解不透彻）WA，赛后被卡常，然后从 TLE 一堆到 TLE 8 个然后因为实现太丑最后一个点死活卡不过去。  
然后玄学调块长，没想到块长 $B=70$ 居然卡过了。  
卡常建议：
- **手调块长**。最重要的一个。
- 开 O3 与一堆其他的。
- 快读。
- 不要 ```define int long long```。
   
总时间复杂度 $O(n\omega\sqrt{n})$，其中 $\omega=500$。  
除了最后一个点很慢外其他点不超过 1.4s。
## 代码实现
https://atcoder.jp/contests/abc426/submissions/69884321

---

### 题解 15：题解：AT_abc426_g [ABC426G] Range Knapsack Query

- 作者：xiao7_Mr_10_（UID 961149）
- 发布时间：2025-10-08 08:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pqwm0waf

区间询问，考虑分治处理。

设目前分治区间为 $[l,r]$，分治中心为 $mid$。每次考虑处理**跨越中心**的询问。

对 $[l,mid]$ 做一个后缀背包，$f_{i,j}$ 表示说 $[i,mid]$ 容量为 $j$ 的背包最大收益，$g_{i,j}$ 表示说 $[mid+1,r]$ 容量为 $j$ 的背包最大收益。假设一个询问的容量为 $V$，枚举 $f$ 用了容量 $i$，则贪心选取 $g$ 用了容量 $V-i$。

做到 $O(nV \log n + qV)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=4e4+5,M=2e5+5,maxn=5e2;
struct Point{
	int l,r,k,id;
}wt[M],wt1[M],wt2[M];
int n,m,h[N],w[N],ans[M],f[N][505];
void work(int l,int r,int l1,int r1){
	if(l1>r1)return;
	if(l==r){
		for(int i = l1;i <= r1;i++)
			if(wt[i].k>=h[l])
				ans[wt[i].id]=w[l];
		return;
	}int mid=(l+r)>>1;
	memset(f[mid],0,sizeof(f[mid]));
	for(int i = h[mid];i <= maxn;i++)f[mid][i]=w[mid];
	for(int i = mid-1;i >= l;i--){
		for(int j = 0;j <= maxn;j++)f[i][j]=f[i+1][j];
		for(int j = maxn;j >= h[i];j--)f[i][j]=max(f[i][j],f[i][j-h[i]]+w[i]);
	}memset(f[mid+1],0,sizeof(f[mid+1]));
	for(int i = h[mid+1];i <= maxn;i++)f[mid+1][i]=w[mid+1];
	for(int i = mid+2;i <= r;i++){
		for(int j = 0;j <= maxn;j++)f[i][j]=f[i-1][j];
		for(int j = maxn;j >= h[i];j--)f[i][j]=max(f[i][j],f[i][j-h[i]]+w[i]);
	}int cnt1=0,cnt2=0;
	for(int i = l1;i <= r1;i++){
		if(wt[i].l<=mid&&wt[i].r<=mid)wt1[++cnt1]=wt[i];
        else if(wt[i].l>mid&&wt[i].r>=mid)wt2[++cnt2]=wt[i];
		else for(int j = 0;j <= wt[i].k;j++)ans[wt[i].id]=max(ans[wt[i].id],f[wt[i].l][j]+f[wt[i].r][wt[i].k-j]);
	}
	for(int i = 1;i <= cnt1;i++)wt[l1+i-1]=wt1[i];
	for(int i = 1;i <= cnt2;i++)wt[l1+i+cnt1-1]=wt2[i];
	work(l,mid,l1,l1+cnt1-1),work(mid+1,r,l1+cnt1,l1+cnt1+cnt2-1);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin >> n;
	for(int i = 1;i <= n;i++)cin >> h[i] >> w[i];
	cin >> m;
	for(int i = 1;i <= m;i++)cin >> wt[i].l >> wt[i].r >> wt[i].k,wt[i].id=i;work(1,n,1,m);
	for(int i = 1;i <= m;i++)cout << ans[i] << "\n";
	return 0;
}
```

---

### 题解 16：第一次看到 G 出原题的

- 作者：pystraf11（UID 1068414）
- 发布时间：2025-10-05 14:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/49lrsy4t

::::info[Preface]{open}
这不我们 P6240 吗？

~~盐都不盐了，G 竟然出原题~~
::::

# Description
给定 $n$ 个物品，第 $i$ 个物品的费用为 $w_i$，价值为 $v_i$。

$q$ 次查询 $(l,r,k)$，你要求出：从编号在 $[l,r]$ 内的物品中任意挑选，那么在总费用 $\le k$ 的前提下，总价值最大是多少。

# Limitations
$1\le n\le 2\times 10^4$

$1\le q\le 2\times 10^5$

$1\le w_i,k\le 500$

$1\le v_i\le 10^9$

$2\text{s},1024\text{MB}$

# Solution
设 $d=\max w_i$。

可以把 01 背包看作一个可以 $O(d)$ 插入单个物品，$O(d^2)$ 合并的黑盒。

那么暴力就是用线段树维护，总共要合并 $O((n+q)\log n)$ 次，所以复杂度是 $O(d^2(n+q)\log n)$，显然过不去。

但是这题不带修，可以离线下来 **猫树分治**，设当前处理到 $(l,r,Q)$，其中 $l,r$ 为当前区间，$Q$ 为当前询问集合。

- 若 $l=r$，则每个查询的答案为 $[k\ge w_l]\times v_l$。
- 否则设中点为 $\text{mid}$，首先对每个 $i\in[l,\text{mid}]$，预处理 $S(i,j)$ 表示编号在 $[i,\text{mid}]$ 的物品的背包（其中 $j$ 是费用）。
- 然后对每个 $i\in[\text{mid}+1,r]$，预处理 $T(i,j)$ 表示编号在 $[\text{mid}+1,i]$ 的物品的背包，以上两步可以用单次 $O(k)$ 的插入实现。
- 接着考虑每个询问 $(L,R,k)\in Q$：
- 若 $R\le \text{mid}$，则询问区间在左半边，丢进 $Q_a$ 中。
- 若 $L> \text{mid}$，则询问区间在右半边，丢进 $Q_b$ 中。
- 否则询问跨过 $\text{mid}$，利用刚才预处理的数组，可得答案为 $\max_{i=0}^k S(L,i)+T(R,k-i)$。
- 处理完后，接着递归 $(l,\text{mid},Q_a)$ 和 $(\text{mid}+1,r,Q_b)$。

这样做的时间复杂度为 $O(d(n\log n+q))$，可过。

[submission](https://atcoder.jp/contests/abc426/submissions/69826747)

---

### 题解 17：ABC426G

- 作者：Register_int（UID 406941）
- 发布时间：2025-10-04 21:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q9hc2gg6

你发现没法直接线段树草过去的本质，是因为背包合并要 $O(V^2)$ 太菜了。所以离线做分治，规避掉背包合并改成背包插入和求单点即可。时间复杂度 $O(nV\log n+mV)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e4 + 10;
const int MAXM = 2e5 + 10;
const int MAXV = 5e2 + 10;

struct node {
	int l, r, c, id;
	node(int l = 0, int r = 0, int c = 0, int id = 0) : l(l), r(r), c(c), id(id) {}
};

int n, m, a[MAXN], w[MAXN]; ll dp[MAXN][MAXV], ans[MAXM];

inline 
void solve(int l, int r, vector<node> q) {
	if (l == r) {
		for (node x : q) if (a[l] <= x.c) ans[x.id] = w[l];
		return ;
	}
	int mid = l + r >> 1; vector<node> ql, qr;
	for (int i = 0; i <= 500; i++) dp[mid][i] = dp[mid + 1][i] = 0;
	dp[mid][a[mid]] = w[mid];
	for (int i = mid - 1; i >= l; i--) {
		for (int j = 0; j <= 500; j++) dp[i][j] = dp[i + 1][j];
		for (int j = a[i]; j <= 500; j++) dp[i][j] = max(dp[i][j], dp[i + 1][j - a[i]] + w[i]);
	}
	dp[mid + 1][a[mid + 1]] = w[mid + 1];
	for (int i = mid + 2; i <= r; i++) {
		for (int j = 0; j <= 500; j++) dp[i][j] = dp[i - 1][j];
		for (int j = a[i]; j <= 500; j++) dp[i][j] = max(dp[i][j], dp[i - 1][j - a[i]] + w[i]);
	}
	for (int i = l; i <= r; i++) {
		for (int j = 1; j <= 500; j++) dp[i][j] = max(dp[i][j], dp[i][j - 1]);
	}
	for (node x : q) {
		if (x.r <= mid) { ql.emplace_back(x); continue; }
		if (x.l > mid) { qr.emplace_back(x); continue; }
		for (int i = 0; i <= x.c; i++) ans[x.id] = max(ans[x.id], dp[x.l][i] + dp[x.r][x.c - i]);
	}
	if (!ql.empty()) solve(l, mid, ql);
	if (!qr.empty()) solve(mid + 1, r, qr);
}

vector<node> q;

int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]), scanf("%d", &w[i]);
	scanf("%d", &m);
	for (int i = 1, l, r, c; i <= m; i++) {
		scanf("%d%d%d", &l, &r, &c), q.emplace_back(l, r, c, i);
	}
	solve(1, n, q);
	for (int i = 1; i <= m; i++) printf("%lld\n", ans[i]);
}
```

---

