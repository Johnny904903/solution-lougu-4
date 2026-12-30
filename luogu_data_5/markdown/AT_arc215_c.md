# AT_arc215_c [ARC215C] Strong Surname

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc215_c

## 题目描述

有 $N$ 个人，每个人的姓氏各不相同，第 $i$ 个人的姓氏对应参数为 $(X_i, Y_i, Z_i)$。不同的姓氏可能有相同的参数。接下来会发生 $N-1$ 次如下事件：

- 有两个人成为父母，并且生出一个孩子。两位父母死亡。孩子会选择两位父母中较强的姓氏作为自己的姓氏。如果一个姓氏的参数 $(x_1, y_1, z_1)$ 满足 $x_1 > x_2$、$y_1 > y_2$、$z_1 > z_2$，则它比参数为 $(x_2, y_2, z_2)$ 的姓氏更强。如果两位父母的姓氏都不更强于对方，孩子会随机选择其中一个父母的姓氏。

请你求出，对于所有 $N$ 个人中，有多少个人的姓氏有可能成为最后仅剩下那个人的姓氏。

有 $T$ 组测试数据，请分别求解。

## 输入格式

输入由标准输入给出，格式如下：

> $T$
> 
> $\text{case}_1$
> 
> $\text{case}_2$
> 
> $\vdots$
> 
> $\text{case}_T$

每组测试数据的格式为：

> $N$
> 
> $X_1$  $Y_1$  $Z_1$
> 
> $X_2$  $Y_2$  $Z_2$
> 
> $\vdots$
> 
> $X_N$  $Y_N$  $Z_N$

## 输出格式

输出 $T$ 行。

第 $i$ 行输出第 $i$ 个测试用例中，有多少个人的姓氏有可能成为最后剩下的那个人的姓氏。

## 样例

### 样例输入 #1

```text
3
4
3 4 4
2 2 2
4 3 3
1 1 1
3
2 1 1
1 2 1
1 1 2
3
2 2 2
2 2 2
1 1 1
```

### 样例输出 #1

```text
2
3
2
```

## 提示

### 样例解释 1

以第一个测试用例为例，下面是可能的事件序列。

设姓氏 $i$ 表示第 $i$ 个人的姓氏。

- 拥有姓氏 $2$ 和姓氏 $4$ 的人成为父母。姓氏 $2$ 更强，因此孩子的姓氏为 $2$。
- 拥有姓氏 $2$ 和姓氏 $3$ 的人成为父母。姓氏 $3$ 更强，因此孩子的姓氏为 $3$。
- 拥有姓氏 $1$ 和姓氏 $3$ 的人成为父母。姓氏 $1$ 和姓氏 $3$ 互不更强，因此孩子可以选择 $1$ 或 $3$ 作为姓氏。

姓氏 $2$ 和 $4$ 都不可能成为最后剩下的人的姓氏，所以答案为 $2$。

### 数据范围

- $1 \le T \le 2 \times 10^5$
- $2 \le N \le 2 \times 10^5$
- $1 \le X_i, Y_i, Z_i \le N$
- 所有测试用例中 $N$ 的总和不超过 $2 \times 10^5$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc215_c [ARC215C] Strong Surname

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-02-25 11:18
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/99vmb5sf

诈骗题。

## 题意

给定 $N$ 个三元组 $(x_i,y_i,z_i)$，你需要进行 $N-1$ 次操作，每次操作选择两个三元组 $(x_i,y_i,z_i),(x_j,y_j,z_j)$，若 $x_i>x_j,y_i>y_j,z_i>z_j$ 都成立则保留 $i$，否则任意保留一个并弃置另一个，求有多少个三元组可能成为最后剩下的三元组。

## Solution

设答案集合为 $S$，$mx$ 为集合内 $x$ 最小值，$my,mz$ 同理。

我们先找到一个肯定能成为最后一个的三元组 $(x_i,y_i,z_i)$，将其加入 $S$，并更新 $mx,my,mz$，然后不断执行如下操作：

找到所有 $x_i\ge mx$ 或 $y_i\ge my$ 或 $z_i\ge mz$ 的 $i$ 将其加入 $S$。

一直到找不到为止，得到的就是答案集合了，这一步可以用指针在 $\mathcal O(V)$ 的时间实现，由于 $V=N$ 因此复杂度是 $O(N)$ 的。

正确性其实比较显然。

+ 若找到了一个这样的 $i$，设 $x_i\ge mx$，$S$ 中存在一个 $j$ 满足 $x_j=mx$，则由于存在一组操作序列使得 $j$ 可以留到最后，我们不妨在原操作的基础上不对 $i$ 进行操作，然后最后再对 $(i,j)$ 进行一次操作就能把 $i$ 留到最后。
+ 若找不到，则剩下的所有三元组都一定严格小于 $S$ 中的三元组，无论如何都一定会被 $S$ 中的某个元素淘汰掉。

~~是的没错，这道题和三维偏序没有半点关系，赛时耗了我半天。~~

::::success[Code]
```cpp
void solve(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i)
		vx[i].clear(),vy[i].clear(),vz[i].clear();
	ll mnx(0),mny(n+1),mnz(n+1),lx(n+1),ly(n+1),lz(n+1);
	int ans(0);
	for(int i=1;i<=n;++i){
		scanf("%lld%lld%lld",&t[i].x,&t[i].y,&t[i].z);
		vx[t[i].x].push_back(i);
		vy[t[i].y].push_back(i);
		vz[t[i].z].push_back(i);
		mnx=max(mnx,t[i].x),ck[i]=0;
	}
	while(mnx<lx||mny<ly||mnz<lz){
		int mx(mnx),my(mny),mz(mnz);
		for(int i=mx;i<lx;++i)
			for(auto x : vx[i])
				mny=min(mny,t[x].y),mnz=min(mnz,t[x].z),ck[x]=1;
		for(int i=my;i<ly;++i)
			for(auto x : vy[i])
				mnx=min(mnx,t[x].x),mnz=min(mnz,t[x].z),ck[x]=1;
		for(int i=mz;i<lz;++i)
			for(auto x : vz[i])
				mnx=min(mnx,t[x].x),mny=min(mny,t[x].y),ck[x]=1;
		lx=mx,ly=my,lz=mz;
	}
	for(int i=1;i<=n;++i)
		ans+=ck[i];
	printf("%d\n",ans);
}
```

::::

---

### 题解 2：题解：AT_arc215_c [ARC215C] Strong Surname

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2026-03-01 18:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/o4pal22u

讲一个比较神奇的做法。

首先我们发现只要一个三元组只要有一个属性比另一个三元组强就能将另一个淘汰掉，考虑转化成图论问题，找到每个三元组能直接淘汰掉的三元组，并建一条边。

暴力建边显然不行，我们对三元组每一个属性排序，排三次，然后从大到小建出三条淘汰链，这样复杂度是 $O(n\log n)$ 或 $O(n)$ 的。

这时我们就成功将问题转化为了以下问题：
> 给定一个 $n$ 个点 $3n$ 条边的有向图，对于每个点，求出是否能够经过若干条边到达所有点。

这个就是 scc 缩点板子了。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define all(v) v.begin(),v.end()
#define rall(v) v.rbegin(),v.rend()
bool st;
using namespace std;
/*Ctrl+Alt+G F*/
namespace AC{
namespace Fread{const int SIZE=1<<16;char buf[SIZE],*S,*T;inline char getchar(){if(S==T){T=(S=buf)+fread(buf,1,SIZE,stdin);if(S==T)return'\n';}return *S++;}}namespace Fwrite{const int SIZE=1<<16;char buf[SIZE],*S=buf,*T=buf+SIZE;inline void flush(){fwrite(buf,1,S-buf,stdout);S=buf;}inline void putchar(char c){*S++=c;if(S==T)flush();}struct NTR{~NTR(){flush();}}ztr;}
#define getchar Fread::getchar
#define putchar Fwrite::putchar
#define Setprecision 15
#define between ' '
template<typename T>struct is_char{static constexpr bool value=(std::is_same<T,char>::value||std::is_same<T,signed char>::value||std::is_same<T,unsigned char>::value);};template<typename T>struct is_integral_ex{static constexpr bool value=(std::is_integral<T>::value||std::is_same<T,__int128>::value)&&!is_char<T>::value;};template<typename T>struct is_floating_point_ex{static constexpr bool value=std::is_floating_point<T>::value||std::is_same<T,__float128>::value;};namespace Fastio{struct Reader{template<typename T>typename std::enable_if_t<std::is_class<T>::value,Reader&>operator>>(T&x){for(auto &y:x)*this>>y;return *this;}template<typename T>typename std::enable_if_t<is_integral_ex<T>::value,Reader&>operator>>(T&x){char c=getchar();short f=1;while(c<'0'||c>'9'){if(c=='-')f*=-1;c=getchar();}x=0;while(c>='0'&&c<='9'){x=(x<<1)+(x<<3)+(c^48);c=getchar();}x*=f;return *this;}template<typename T>typename std::enable_if_t<is_floating_point_ex<T>::value,Reader&>operator>>(T&x){char c=getchar();short f=1,s=0;x=0;T t=0;while((c<'0'||c>'9')&&c!='.'){if(c=='-')f*=-1;c=getchar();}while(c>='0'&&c<='9'&&c!='.')x=x*10+(c^48),c=getchar();if(c=='.')c=getchar();else return x*=f,*this;while(c>='0'&&c<='9')t=t*10+(c^48),s++,c=getchar();while(s--)t/=10.0;x=(x+t)*f;return*this;}template<typename T>typename std::enable_if_t<is_char<T>::value,Reader&>operator>>(T&c){c=getchar();while(c=='\n'||c==' '||c=='\r')c=getchar();return *this;}Reader&operator>>(char*str){int len=0;char c=getchar();while(c=='\n'||c==' '||c=='\r')c=getchar();while(c!='\n'&&c!=' '&&c!='\r')str[len++]=c,c=getchar();str[len]='\0';return*this;}Reader&operator>>(std::string&str){str.clear();char c=getchar();while(c=='\n'||c==' '||c=='\r')c=getchar();while(c!='\n'&&c!=' '&&c!='\r')str.push_back(c),c=getchar();return*this;}Reader(){}}cin;const char endl='\n';struct Writer{typedef __int128 mxdouble;template<typename T>typename std::enable_if_t<std::is_class<T>::value,Writer&>operator<<(T x){for(auto &y:x)*this<<y<<between;*this<<'\n';return *this;}template<typename T>typename std::enable_if_t<is_integral_ex<T>::value,Writer&>operator<<(T x){if(x==0)return putchar('0'),*this;if(x<0)putchar('-'),x=-x;static int sta[45];int top=0;while(x)sta[++top]=x%10,x/=10;while(top)putchar(sta[top]+'0'),--top;return*this;}template<typename T>typename std::enable_if_t<is_floating_point_ex<T>::value,Writer&>operator<<(T x){if(x<0)putchar('-'),x=-x;x+=pow(10,-Setprecision)/2;mxdouble _=x;x-=(T)_;static int sta[45];int top=0;while(_)sta[++top]=_%10,_/=10;if(!top)putchar('0');while(top)putchar(sta[top]+'0'),--top;putchar('.');for(int i=0;i<Setprecision;i++)x*=10;_=x;while(_)sta[++top]=_%10,_/=10;for(int i=0;i<Setprecision-top;i++)putchar('0');while(top)putchar(sta[top]+'0'),--top;return*this;}template<typename T>typename std::enable_if_t<is_char<T>::value,Writer&>operator<<(T c){putchar(c);return*this;}Writer&operator<<(char*str){int cur=0;while(str[cur])putchar(str[cur++]);return *this;}Writer&operator<<(const char*str){int cur=0;while(str[cur])putchar(str[cur++]);return*this;}Writer&operator<<(std::string str){int st=0,ed=str.size();while(st<ed)putchar(str[st++]);return*this;}Writer(){}void flush(){Fwrite::flush();}}cout;}
#undef Setprecision
using Fastio::cin;
using Fastio::cout;
using Fastio::endl;
using istream=Fastio::Reader;
using ostream=Fastio::Writer;
vector<int>g[200010];
vector<vector<int>>scc;
int dfn[200010],low[200010],stk[200010],top,ins[200010],tim;
void tarjan(int u){
	dfn[u]=low[u]=++tim;stk[++top]=u;ins[u]=1;
	for(int v:g[u]){
		if(!dfn[v]){
			tarjan(v);
			low[u]=min(low[u],low[v]);
		}else if(ins[v]){
			low[u]=min(low[u],dfn[v]);
		}
	}
	if(dfn[u]==low[u]){
		scc.push_back({});
		while(1){
			int x=stk[top--];
			ins[x]=0;
			scc.back().push_back(x);
			if(x==u)break;
		}
	}
}
void solve(){
	int n;
	cin>>n;
	for(int i=0;i<=n;i++)g[i].clear(),dfn[i]=low[i]=stk[i]=ins[i]=0;
	scc.clear();
	top=tim=0;
	vector<array<int,4>>v(n);
	for(int i=0;i<n;i++){
		cin>>v[i][0]>>v[i][1]>>v[i][2];
		v[i][3]=i;
	}
	sort(all(v),[&](array<int,4>a,array<int,4>b){return a[0]>b[0];});
	for(int i=0;i<n-1;i++){
		if(v[i][0]==v[i+1][0])g[v[i+1][3]].push_back(v[i][3]);
		g[v[i][3]].push_back(v[i+1][3]);
	}
	sort(all(v),[&](array<int,4>a,array<int,4>b){return a[1]>b[1];});
	for(int i=0;i<n-1;i++){
		if(v[i][1]==v[i+1][1])g[v[i+1][3]].push_back(v[i][3]);
		g[v[i][3]].push_back(v[i+1][3]);
	}
	sort(all(v),[&](array<int,4>a,array<int,4>b){return a[2]>b[2];});
	for(int i=0;i<n-1;i++){
		if(v[i][2]==v[i+1][2])g[v[i+1][3]].push_back(v[i][3]);
		g[v[i][3]].push_back(v[i+1][3]);
	}
	for(int i=0;i<n;i++)if(!dfn[i])tarjan(i);
	cout<<scc.back().size()<<endl;

}
}
bool ed;
signed main(){
#ifdef debug
	cerr<<"----------------------------------- START -----------------------------------\n";
#endif
	int t=1;
	cin>>t;
	while(t--)AC::solve();
#ifdef debug
	cerr<<"\n--------------------------------- INPUT END ---------------------------------\n";
	AC::cout.flush();
	cerr<<"\n------------------------------------ END ------------------------------------\n";
	cerr<<setprecision(3)<<fixed<<"Total Memory : "<<left<<setw(10)<<(&ed-&st)/1048576.0<<" \tMB\n"<<"               "<<left<<setw(10)<<(&ed-&st)/1024.0<<" \tKB\n"<<"               "<<left<<setw(10)<<(&ed-&st)<<" \tByte\n";
#endif
}
```

---

### 题解 3：题解：AT_arc215_c [ARC215C] Strong Surname

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-08-29 08:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dn1oz6pk

下面称 $i$ 比 $j$「更为厉害」，当且仅当 $X_i > X_j \land Y_i > Y_j \land Z_i > Z_j$。

下面称 $i$ 和 $j$「彼此彼此」，当且仅当 $i$ 不比 $j$「更为厉害」，$j$ 也不比 $i$「更为厉害」。

我们考虑这样一个朴素的想法：如果存在一个 $i$，它比 $\forall j \in [1,i) \cup (i,n]$ 要么「更为厉害」要么「彼此彼此」，那么 $i$ 一定是有可能成为最后的名字的。

此时如果存在一个 $j$ 与 $i$「彼此彼此」，那么可以先让 $i$ 把不是 $j$ 的全部肘飞，然后再让 $j$ 肘飞 $i$。因此，最后 $j$ 一定也有可能成为最后的名字。

此时如果存在一个 $k$ 与 $j$「彼此彼此」，那么可以先让 $i$ 把不是 $j$ 和 $k$ 的全部肘飞，然后再让 $j$ 肘飞 $i$，再让 $k$ 肘飞 $j$。因此，最后 $k$ 一定也有可能成为最后的名字。

以此类推。

我们可以发现，可以先找到一个能肘飞所有人的 $i$，再找出和 $i$「彼此彼此」的 $j$，再根据 $j$ 同理去扩展别的答案。

这样做有两个问题：

- 如何保证 $i$ 的存在性？事实上，取 $i$ 作为某一维度上的最大者即可。
- 如何保证所有能成为答案的 $k$ 能通过这种方式扩展得到？我们使用反证法进行证明（如果会证请略过）。

  - 如果 $k$ 不是通过这种方式扩展得到，显然，$i$ 比 $k$「更为厉害」，那么 $k$ 是不可能直接打败 $i$ 的，必须找一个与自己「彼此彼此」的 $j$ 把 $i$ 肘飞（直接或间接，这里为了方便只考虑直接的情况，间接是同理的）。
  - 但由于 $i$ 比 $j$ 不是「更为厉害」就是「彼此彼此」，想让 $j$ 把 $i$ 肘飞 $j$ 就必须与 $i$「彼此彼此」，也就是说，$i$ 与 $j$「彼此彼此」，$j$ 与 $k$「彼此彼此」，这与 $k$ 不是通过这种方式扩展得到矛盾。

每次扩展到一个 $j$ 不是每次都要扫一遍数组扩展新的 $k$，时间复杂度 $O(n^2)$。事实上根据第一个问题的启发，我们可以按 $X$ 或 $Y$ 或 $Z$ 从大往小扩展保证有序，方便利用类似双指针的东西维护。将三维分别降序排序，然后维护三个滑动窗口表示可作为扩展新元素的元素。每次从三个滑动窗口的左端点中随便选择一个作为扩展者，扩展到一个新元素 $(X,Y,Z)$ 的时候就更新三个滑动窗口的右端点 $R_x,R_y,R_z$ 为 $\max(R_x,X),\max(R_y,Y),\max(R_z,Z)$ 即可。这样时间复杂度就是 $O(n \log n)$ 的。

:::success[CODE]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5;
int T, n;
bool vis[maxn];
int pa[maxn], pb[maxn], pc[maxn];
struct V {
    int p, w;
}a[maxn], b[maxn], c[maxn];
inline bool cmp(V x, V y) {
    return x.w > y.w;
}
inline void GOGOGO() {
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i].w >> b[i].w >> c[i].w;
        a[i].p = b[i].p = c[i].p = i;
        vis[i] = 0;
    }
    sort(a + 1, a + n + 1, cmp);
    sort(b + 1, b + n + 1, cmp);
    sort(c + 1, c + n + 1, cmp);
    for (int i = 1; i <= n; i++) pa[a[i].p] = i, pb[b[i].p] = i, pc[c[i].p] = i;
    int l1 = 1, l2 = 1, l3 = 1, r1 = 1, r2 = 1, r3 = 1;
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        while (l1 <= r1 && vis[a[l1].p]) l1++;
        while (l2 <= r2 && vis[b[l2].p]) l2++;
        while (l3 <= r3 && vis[c[l3].p]) l3++;
        while (r1 < n && a[r1].w == a[r1 + 1].w) r1++;
        while (r2 < n && b[r2].w == b[r2 + 1].w) r2++;
        while (r3 < n && c[r3].w == c[r3 + 1].w) r3++;
        if (l1 <= r1) {
            int x = a[l1].p;
            vis[x] = 1;
            r2 = max(r2, pb[x]), r3 = max(r3, pc[x]);
            l1++;
            ans++;
        } else if (l2 <= r2) {
            int x = b[l2].p;
            vis[x] = 1;
            r1 = max(r1, pa[x]), r3 = max(r3, pc[x]);
            l2++;
            ans++;
        } else if (l3 <= r3) {
            int x = c[l3].p;
            vis[x] = 1;
            r1 = max(r1, pa[x]), r2 = max(r2, pb[x]);
            l3++;
            ans++;
        } else break;
    }
    cout << ans << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::
欢迎找错，欢迎 hack。

---

### 题解 4：题解：AT_arc215_c [ARC215C] Strong Surname

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-27 10:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qsza2acz

呈现思考过程。以下 $\land$ 指“与”，$\lor$ 指“或”。

## Solution

你发现对于 $i$，若不存在 $x_j>x_i$，则 $i$ 一定能留下。$y,z$ 同理。

所以必然可以先找出一个可以留下的 $i$。若 $j$ 满足 $x_j<x_i\land y_j<y_i\land z_j<z_i$，那么 $j$ 就不能留下，剩下的都能留下。

因此得出留下的条件为 $x_j\ge x_i\lor y_j\ge y_i\lor z_j\ge z_i$。把这些 $j$ 都加进答案。

然后你可以用新加入的 $j$ 扩展别的答案，直到不能扩展为止答案就找完了。需要维护答案集合中 $x,y,z$ 的最小值 $mx,my,mz$。一个新的 $k$ 满足 $x_k\ge mx\lor y_k\ge my\lor z_k\ge mz$ 即可加入答案。

直接做是 $O(n^2)$，你发现每次考虑的都是值域的一段后缀，会重复考虑，记三个指针表示上一次找到哪里即可。最后复杂度是 $O(n)$。

**[Code By CommandSR (uid 844860)](https://atcoder.jp/contests/arc215/submissions/78720096)**

---

### 题解 5：ARC215C

- 作者：stripe_python（UID 928879）
- 发布时间：2026-02-22 23:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e08itahx

赛时：场切了嘻嘻，感觉我做法好精妙啊。   
赛后：不是怎么有简单结论做法啊，怎么几行代码写完了，跟你们这些会结论的人拼了 /fn

考虑图论建模，对于两个人 $i,j$，若 $i$ 有赢过 $j$ 的可能，即 $x_i \ge x_j \lor y_i \ge y_j \lor z_i \ge z_j$，则连一条单向边 $i \to j$。

不难发现我们建出了一张 $n$ 个点、$O(n^2)$ 条边的竞赛图。对该竞赛图 tarjan 缩点后，零入度 SCC 的大小即为答案，复杂度 $O(n^2)$。

LA 群里声称这个东西能过，但是我赛时没敢写。

考虑前缀优化建图。因为连边的条件是逻辑或，我们只需要对 $x,y,z$ 三个维度分别做优化建图。

以 $x$ 为例，我们将 $x$ 离散化。设共有 $m$ 个不同的 $x$，则新建 $m$ 个虚点。在虚点内部，对于每个 $1 \le i < m$，连边 $i+1 \to i$ 表示 $i+1$ 严格强于 $i$。

对于每个 $x_i$，我们找到离散化后其对应的虚点 $p$，则 $x_i$ 在原竞赛图上的效果可以等效到 $p$ 的效果，故建立 $i \leftrightarrow p$ 的双向边。

仍然对图跑 tarjan 缩点，零入度 SCC 的大小即为答案。复杂度 $O(n \log n)$，瓶颈在于离散化。

::::info[赛时代码]
```cpp
const int N = 8e5 + 5;
int n, x[N], y[N], z[N];
vector<int> e[N];
void A(int u, int v) {e[u].emplace_back(v);}

void build(int *x, int& off) {
	vector<int> d(x + 1, x + n + 1);
	sort(d.begin(), d.end()), d.erase(unique(d.begin(), d.end()), d.end());
	int m = d.size();
	for (int i = 1; i < m; i++) A(i + 1 + off, i + off);
	for (int i = 1; i <= n; i++) {
		int p = lower_bound(d.begin(), d.end(), x[i]) - d.begin();
		A(i, p + 1 + off), A(p + 1 + off, i);
	}
	off += m;
}

int dn, cnt, dfn[N], low[N], ins[N], belong[N], deg[N];
stack<int> st;

void tarjan(int u) {
	dfn[u] = low[u] = ++dn, ins[u] = true, st.emplace(u);
	for (int v : e[u]) {
		if (!dfn[v]) tarjan(v), low[u] = min(low[u], low[v]);
		else if (ins[v]) low[u] = min(low[u], dfn[v]);
	}
	if (low[u] != dfn[u]) return;
	cnt++; int v;
	do {
		v = st.top(), st.pop();
		ins[v] = false, belong[v] = cnt;
	} while (u != v);
}

void _main() {
	for (int i = 1; i <= 4 * n; i++) e[i].clear();
	fill(dfn + 1, dfn + 4 * n + 1, 0), fill(low + 1, low + 4 * n + 1, 0);
	fill(ins + 1, ins + 4 * n + 1, 0), fill(belong + 1, belong + 4 * n + 1, 0);
	fill(deg + 1, deg + cnt + 1, 0), dn = 0, cnt = 0;
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> x[i] >> y[i] >> z[i];
	int m = n;
	build(x, m), build(y, m), build(z, m);
	for (int i = 1; i <= m; i++) if (!dfn[i]) tarjan(i);
	for (int u = 1; u <= m; u++) {
		for (int v : e[u]) {
			if (belong[u] != belong[v]) deg[belong[v]]++;
		}
	}
	int pos = find(deg + 1, deg + cnt + 1, 0) - deg, res = 0;
	for (int i = 1; i <= n; i++) {
		if (belong[i] == pos) res++;
	}
	cout << res << '\n';
} 
```
::::

---

### 题解 6：题解：AT_arc215_c [ARC215C] Strong Surname

- 作者：lcx_13456（UID 1122818）
- 发布时间：2026-03-07 17:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bnyars2x

[at传送门](https://atcoder.jp/contests/arc215/tasks/arc215_c)

提供一种较为简单的方法。

我们要寻找一个三元组集合 $S$，这里面的每个三元组都应该满足下面条件：

-  $S$ 中所有人的 $x$ 的最小值，大于不在 $S$ 中所有人的 $x$ 的最大值。

-  $S$ 中所有人的 $y$ 的最小值，大于不在 $S$ 中所有人的 $y$ 的最大值。

-  $S$ 中所有人的 $z$ 的最小值，大于不在 $S$ 中所有人的 $z$ 的最大值。

解决方法：对这些三元组按照 $x$ 的大小排序，统计前缀最大值，然后从后往前遍历，维护所有 $x,y,z$ 的最小值，比较一下，符合要求即为答案。

题目不难，稍加思考便可理解。

[My Submission And Code](https://atcoder.jp/contests/arc215/submissions/73877543)

---

