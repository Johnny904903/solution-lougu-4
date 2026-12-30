# AT_abc453_e [ABC453E] Team Division

- 难度：提高+/省选−（difficulty=4）
- 标签：排列组合, 逆元, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc453_e

## 题目描述

将选手 $1$、选手 $2$、$\ldots$、选手 $N$ 这 $N$ 个人分成两个（可区分的）队伍 $A$ 和 $B$，要求满足以下所有条件。

- 每个队伍由至少 $1$ 名选手组成。
- 每名选手恰好属于队伍 $A$ 或队伍 $B$ 中的其中一个。
- 选手 $i$ 所属的队伍中，人数必须在 $L_i$ 到 $R_i$ 之间。

请计算满足条件的分组方式有多少种，并输出该数值除以 $998244353$ 的余数。
注意，如果存在某位选手在两种分组方式中属于不同的队伍，则这两种分组方式被视为不同。

## 输入格式

输入以以下形式从标准输入中给出。

> $ N $ \
>  $ L_1 $   $ R_1 $\
>  $ L_2 $   $ R_2 $\
>  $ \vdots $\
>  $ L_N $   $ R_N $

## 输出格式

输出满足条件的划分方式的总数除以 $998244353$ 的余数。

## 样例

### 样例输入 #1

```text
3
1 1
1 2
2 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6
1 5
1 5
2 5
1 3
3 5
2 5
```

### 样例输出 #2

```text
30
```

## 提示

### 示例说明 1

以下两种分法满足条件。

- 运动员 $1$：队伍 $A$，运动员 $2$：队伍 $B$，运动员 $3$：队伍 $B$。
- 运动员 $1$：队伍 $B$，运动员 $2$：队伍 $A$，运动员 $3$：队伍 $A$。

由于 $2$ 除以 $998244353$ 的余数是 $2$，因此输出 $2$。

### 示例说明 2

满足条件的分法共有 $30$ 种。

### 限制条件

- $2\leq N\leq 2\times 10^5$。
- $1\leq L_i\leq R_i\leq N-1$。
- 所有输入均为整数。

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc453_e [ABC453E] Team Division

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-04-14 15:31
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/6e1713ad

这道题枚举每一个人的贡献是不好做的，考虑枚举两队的人数。

设第 A 队的人数为 $x$，则 B 队有 $n - x$ 个人。

对于第 $i$ 个人来说，如果 $x \in [l_i,r_i]$ 则可以去 A 队，如果 $(n - x) \in [l_i,r_i]$ 则可以去 B 队，如果都满足可以两队可以随便去。

我们记录一下**只能**去 A 队的人数 $cnt_a$，**只能**去 B 队的人数 $cnt_b$，两队都可以去的人数 $cnt_c$。如果 $cnt_a + cnt_b + cntc < n$ 则无解，否则答案为 $\dbinom{cnt_c}{x-cnt_a}$。

若直接暴力维护肯定会超时，上述实际上是在查区间交集，所以我们直接差分即可。

---

### 题解 2：AT_abc453_e [ABC453E] Team Division 题解

- 作者：Zskioaert1106（UID 1072502）
- 发布时间：2026-04-11 21:57
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nmu1abmd

### 前置知识

差分、组合数、乘法逆元。

### 正文

枚举 A 队的人数 $i$，B 队的人数为 $n-i$。

由于两边可以互换，所以默认 $i<n-i$。

所有人可以分为四类：

- 根本没进队的，即 $r<i$ 或 $l>n-i$。这样的人不能出现。

- 必须是 A 队的，即 $l \leqslant i \leqslant r < n-i$。这样的人不能多于 $i$。

- 必须是 B 队的，即 $i < l \leqslant n-i \leqslant r$。这样的人不能多于 $n-i$。

- A 队 B 队都可以的，即 $l \leqslant i$ 且 $n-i \leqslant r$。后三类人加起来必须恰好为 $n$。

在此情况下，有回旋余地的就是第四类人，记这四类人数分别为 $0,cnt_1,cnt_2,cnt_3$，则方案数为 $\dfrac{cnt_3!}{(i-cnt_1)!(cnt_3-i+cnt_1)!}$。（含义为从第四类里选择进 A 队的人）

预处理阶乘和逆元即可。

接下来是如何对每个 $i$，处理出四个 $cnt$。

当读入一个人 $l,r$ 时：

- $cnt_0$：$i \geqslant \max(r,n-l)$；

- $cnt_1$：$l \leqslant i < \min(r+1,n-r)$；

- $cnt_2$：$n-r \leqslant i <\min(l,n-l+1)$；

- $cnt_3$：$i \geqslant \max(l,n-r)$。

注意到都是连续的一段区间，用差分维护即可。

最后，我们求得的是所有 $i<n-i$ 的答案，要乘以 $2$。

然后如果 $n$ 是偶数，还要再加一个 $i=\dfrac{n}{2}$ 的。

除了注意判无解以外没什么细节，代码太丑就不放了。

---

### 题解 3：我不知道题解应该叫什么名字

- 作者：T7_DanieI（UID 903392）
- 发布时间：2026-04-14 08:37
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/x2s2zwan

欸？分组问题只分成两组，我们可不可以直接枚举其中一组有多少人呢？

这样的话，我们只需要想出一个对应的统计信息方法，要求时间复杂度看得过去就行了。

因为这里有人数的限制，我们可以分成三类人：

- 必须去第一组的。

- 必须去第二组的。

- 两组都可以去的。

这个咋统计呢？

我们可以使用差分实现，求其交集，交集就是都可以。分开的两端分别是对应的必须去。

随后，我们可以得到当前人数下的三种情况。

因为我们枚举了第一组的人数，所以我们只需要把随便去的人数中**无序**的选一部分放入第一组就好，这是一个很简单的组合问题。

记得判断无解的情况。

:::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=2e5+5,Mod=998244353;
int mul[N];//预处理阶乘 
int cnt1[N],cnt2[N],cnt3[N];//分别代表：只能放 A，只能放 B，都可以放 

inline int ksm(int a,int b){
	int ans=1;
	while(b){
		if(b&1) ans=(1ll*ans*a)%Mod;
		a=(1ll*a*a)%Mod,b>>=1;
	}
	return ans;
}

inline int C(int n,int m){//C(n,m)
    if(n<m) return 0;
    return (1ll*(1ll*mul[n]*ksm(mul[m],Mod-2))%Mod*ksm(mul[n-m],Mod-2))%Mod;
}

inline int read(){
	int s=0,f=1;char ch=getchar();
	while(!isdigit(ch)){if(ch=='-') f=-1;ch=getchar();}
	while(isdigit(ch)) s=(s<<3)+(s<<1)+(ch^48),ch=getchar();
	return s*f;
}

signed main(){
	int n;cin>>n;mul[0]=1;
	for(int i=1;i<=n;i++) mul[i]=(1ll*mul[i-1]*i)%Mod;
	for(int i=1;i<=n;i++){
		int x=read(),y=read();
		int l=n-y,r=n-x;
		//A:[x,y] B:[l,r]
		int lx=max(x,l),rx=min(r,y);
		if(lx<=rx){//[lx,rx]，两边都行 
			cnt3[rx+1]--;cnt3[lx]++;
			//左边 
			if(x<lx){//只能 A 
				cnt1[lx]--;
				cnt1[x]++;
			}else if(l<lx){//只能 B 
				cnt2[lx]--;
				cnt2[l]++;
			}
			//右边
			if(y>rx){//只能 A 
				cnt1[rx+1]++;
				cnt1[y+1]--;
			}else if(r>rx){
				cnt2[rx+1]++;
				cnt1[r+1]--;
			}
		}else{//没有交集，两端分别必须 
			cnt1[y+1]--;cnt1[x]++;
			cnt2[r+1]--;cnt2[l]++;
		}
	}
	//求差分
	for(int i=1;i<=n;i++) cnt1[i]+=cnt1[i-1],cnt2[i]+=cnt2[i-1],cnt3[i]+=cnt3[i-1]; 
	int ans=0;
	for(int i=1;i<n;i++){//A 组的人数 
		int tmp1=cnt1[i],tmp2=cnt2[i],tmp3=cnt3[i];//只能 A，只能 B，都能
		if(tmp1+tmp2+tmp3!=n || i<tmp1) continue;//分不出来 或 A 组人太多 
		int cho=i-tmp1;//需要分配多少人，这些人是排列组合的 
		ans=(ans+C(tmp3,cho))%Mod;//加法原理 
	}
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc453_e [ABC453E] Team Division

- 作者：majingxuan123（UID 1191031）
- 发布时间：2026-04-12 15:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/cfzhksdm

:::info[闲话]
我 A 题怎么 WA 了？

我 C 题怎么吃了三发罚时？

我 D 题怎么调了一个小时。

我 E 题怎么不会……

啊啊啊啊啊，我怎么这么菜！！！

我该在哪里停留，我问我自己。
:::

简要题意：给定 $n$ 个人的属性 $l_i,r_i$，设 $k$ 为 A 组人数，则 $l_i\le k\le r_i$ 的人能进入 A 组，$l_i\le n-k\le r_i$ 的人能进入 B 组，求把每个人都分配进 A 或 B 组的方案数，每一组至少有一个人。

注意这一步简要题意非常重要，如果转化成别的可能就非常难做了。

那么我们根据简要题意，肯定要枚举 $k$，然后怎么办呢？

对于每个 $k$，求出 $a$ 表示能进 A 队的人数，$b$ 表示能进 $B$ 队的人数，$c$ 表示两个都能去的人数。

根据容斥原理，$a+b-c$ 就是能被分配的人数，这个人数必须等于 $n$，否则不符合题意。

然后还得满足 $k\ge a-c,n-k\ge b-c$，因为 $a-c,b-c$ 表示必须去 A 或 B 组的人数，如果名额不够就炸了。

条件全都满足后，从到哪队都可以的 $c$ 个人中选出 $i-a+c$ 个人给 A 队补充，方案数为 $C_{c}^{i-a+c}$，剩下的人全部支援 B 队，方案数为 $1$，根据乘法原理得到总方案数为 $C_{c}^{i-a+c}$。

$a,b,c$ 的计算用差分实现。

代码也是非常之简单，时间复杂度为 $O(n)$。

:::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10,P=998244353;
int n,l,r; 
int a[N],b[N],c[N];
int fac[N],inv[N];
int power(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=1LL*res*a%P;
		a=1LL*a*a%P;
		b>>=1;
	}
	return res;
}
int C(int n,int m){
	return 1LL*fac[n]*inv[m]%P*inv[n-m]%P;
}
int main(){
	cin>>n;
	fac[0]=1;
	for(int i=1;i<=n;i++){
		cin>>l>>r;
		int x=max(l,n-r),y=min(r,n-l);
		if(x<=y)c[x]++,c[y+1]--;
		a[l]++,a[r+1]--,b[n-r]++,b[n-l+1]--;
		fac[i]=1LL*fac[i-1]*i%P;
	}
	inv[n]=power(fac[n],P-2);
	for(int i=n;i;i--)inv[i-1]=1LL*inv[i]*i%P;
	for(int i=1;i<=n;i++)a[i]+=a[i-1],b[i]+=b[i-1],c[i]+=c[i-1];
	int ans=0;
	for(int i=1;i<n;i++)
		if(a[i]+b[i]-c[i]==n&&a[i]-c[i]<=i&&b[i]-c[i]<=n-i)
			ans=(ans+C(c[i],i-a[i]+c[i]))%P; 
	cout<<ans<<'\n';
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc453_e [ABC453E] Team Division

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-04-13 12:58
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dubkc50y

枚举划分到 A 的数量，可以得到划分到 B 的数量。

因为划分可以对称，我们钦定 A 的数量不多于 B 的数量，此时依然可以计算原始情况的答案。

于是数轴上的对应点 A 在 B 左边，那么如果 A 的左边有一个完整的区间就爆了。B 同理。

所以管辖的区间只会加不会减。

分别维护 A 和 B 可以管辖的区间数量，差分一下是容易的。

如何判断是否所有区间都能被管辖？考虑维护共同管辖的区间数量 $x$，设 $a$ 表示 A 管辖的区间数量，$b$ 表示 B 管辖的区间数量，那么总的被管辖的区间就是 $a+b-x$，于是就好判断了。

如何维护？直接对每个区间动态存 A 和 B 是否管辖，然后求交集，直接 `bitset` 就好。

因为不需要考虑区间的删除，可以对所有增加点上一个 `vector` 把区间打进去，这样就能在 `bitset` 上加点了。

假设现在所有的区间都被管辖且两个指标都做到管辖区间数不低于要求，如何计数？

显然只被一个区间管辖的归属确定可以不管。

于是变量就在于共同管辖的区间。A 需要在这里面接管的数量是固定的，剩下的全部扔给 B，于是直接组合数即可。

时间复杂度 $O(\frac{n^2}\omega)$，应该算是比较劣的。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 200000
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
int a[N+5];
int b[N+5];
vector<int>ve[N+5];
vector<int>ev[N+5];
int A[N+5],inv[N+5];
int C(int n,int m){
    return A[n]*inv[m]%mod*inv[n-m]%mod;
}
inline void solve(){
    int n;
    cin>>n;
    int L=0,R=n;
    for(int i=1;i<=n;i++){
        int l,r;
        cin>>l>>r;
        a[l]++,a[r+1]--;
        b[r]++,b[l-1]--;
        ve[l].push_back(i);
        ev[r].push_back(i);
        L=max(L,l);
        R=min(R,r);
    }
    int ans=0;
    bitset<N+5>bt1,bt2;
    for(int l=1,r=n-1,pwp=a[1],qwq=b[n-1];l<=r&&l<=R&&r>=L;l++,r--,pwp+=a[l],qwq+=b[r]){
        for(int i:ve[l])bt1[i]=1;
        for(int i:ev[r])bt2[i]=1;
        int flc=(bt1&bt2).count();
        if(pwp+qwq-flc<n)continue;
        if(pwp<l)continue;
        if(qwq<r)continue;
        if(l==r)ans+=C(flc,pwp-l);
        else ans+=C(flc,pwp-l)*2;
        ans%=mod;
    }
    cout<<ans;
}
signed main(){
    A[0]=1;
    for(int i=1;i<=N;i++)
    A[i]=A[i-1]*i%mod;
    inv[N]=qpow(A[N]);
    for(int i=N;i;i--)
    inv[i-1]=inv[i]*i%mod;
    int t=1;
    // t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
// 她想到如今已分散的四人。

// 缇亚忒是为了开拓道路。
// 菈琪旭是为了在道路上前进。
// 可蓉是为了摸索道路。
// 潘丽宝则是为了认清道路，因而来到三十八号悬浮岛。

// 四个人手牵着手，一边想着不同的事情，一边走在同一条路上。

// 原来如此，是这么一回事啊。
// 潘丽宝露出笑容。
```

比 G 难想，好笑。

---

### 题解 6：[Solution]「ABC453-E」Team Division

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-04-11 21:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d7fbss9y

由于只有两个组，不妨设组 A 有 $k$ 人，那么组 B 有 $n-k$ 人。

对于第 $i$ 个人：
- 若被分到 A 组，需要满足 $l_i \le k \le r_i$。
- 若被分到 B 组，需要满足 $n-r_i \le k \le n-l_i$。

且每个人只有四种可能的情况：
- 必须去 A 组。
- 必须去 B 组。
- 可以自由选择。
- 无处可去，此时 $k$ 不合法。

所以我们记 $A_k$ 为必须去 A 组的人数，$B_k$ 为必须去 B 组的人数，$F_k$ 为可以自由选择组别的人数。

对于合法的 $k$，需要从 $F_k$ 个自由选择的人中选择 $k-A_k$ 个人加入 A 组，其余分到 B 组。

所以答案为：
$$\sum_{k=1}^{n-1} \binom{F_k}{k-A_k}$$

注意到每个人的限制都是以区间形式给出的，所以可以使用差分优化。

参考代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5,mod=998244353;
int n,l[N],r[N],cntA[N],cntB[N],cntC[N],fac[N],inv[N],ans;
int quick_pow(int x,int y){
    int res=1;
    while(y){
        if(y&1) res=(res*x)%mod;
        x=(x*x)%mod,y>>=1;
    }
    return res;
}
void init(){
    fac[0]=1;
    for(int i=1;i<=n;i++) fac[i]=(fac[i-1]*i)%mod;
    inv[n]=quick_pow(fac[n],mod-2);
    for(int i=n-1;i>=0;i--) inv[i]=(inv[i+1]*(i+1))%mod;
}
int C(int n,int m){
    if(m<0||m>n) return 0;
    return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>l[i]>>r[i];
        cntA[l[i]]++,cntA[r[i]+1]--;
        cntB[n-r[i]]++,cntB[n-l[i]+1]--;
        int L=max(l[i],n-r[i]),R=min(r[i],n-l[i]);
        if(L<=R) cntC[L]++,cntC[R+1]--;
    }
    for(int i=1;i<=n;i++) cntA[i]+=cntA[i-1],cntB[i]+=cntB[i-1],cntC[i]+=cntC[i-1];
    init();
    for(int i=1;i<n;i++){
        int mustA=cntA[i]-cntC[i],mustB=cntB[i]-cntC[i];
    // 注意要特判这一些无解的情况
        if(mustA<0||mustB<0||mustA>i||mustB>n-i) continue;
        if(mustA+mustB+cntC[i]!=n) continue;
        ans=(ans+C(cntC[i],i-mustA))%mod;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 7：题解：AT_abc453_e [ABC453E] Team Division

- 作者：yedalong（UID 1237680）
- 发布时间：2026-04-13 14:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kxhs8fdy

一开始就想到了枚举 $A$ 队的人数。当 $A$ 队人数为 $x$ 人时，$B$ 队的人数显然就是 $n-x$ 人。我们可以通过差分、离线树状数组等方式维护两个队伍都可以待的人数（满足 $l\le\min(x,n-x)\le\max(x,n-x)\le r$），以及必须待在 $A$ 队的人数（满足 $l\le x\le r\land(n-x<l\lor n-x>r)$），将上述的两个人数记为 $a$ 和 $b$，那么这时候贡献的人数其实就是 $\binom{a}{x-b}$。累加即可。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long 
const int mod=998244353;
int n,l,r,diff[200005],ans,jc[200005],inv[200005],t[200005],tree[200005];
vector<int> T[200005];
int lowbit(int x){return x&-x;}
void update(int x){
	while(x<=n){
		tree[x]++;
		x+=lowbit(x);
	}
}
int get_sum(int x){
	int res=0;
	while(x){
		res+=tree[x];
		x-=lowbit(x);
	}
	return res;
}
int qpow(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int C(int n,int m){if(n<m||m<0) return 0;return jc[n]*inv[m]%mod*inv[n-m]%mod;}
signed main(){
	cin>>n;
	for(int i = 1;i<=n;i++)
		cin>>l>>r,diff[l]++,diff[r+1]--,T[r].push_back(l);
	jc[0]=1;
	for(int i = 1;i<=n;i++) jc[i]=jc[i-1]*i%mod;
	inv[n]=qpow(jc[n],mod-2);
	for(int i = n-1;i>=0;i--) inv[i]=inv[i+1]*(i+1)%mod;
	for(int i = 1;i<=n;i++) diff[i]+=diff[i-1];
	for(int i = 1;i<n;i++){
		l=i,r=n-i;
		int tmp;
		for(auto t:T[n-i])
			update(t);
		if(l>r) tmp=t[r];
		else tmp=t[l]=get_sum(l);
		if(diff[i]+diff[n-i]-tmp==n)
			(ans+=C(tmp,i-(n-diff[n-i])))%=mod;
	}
	cout<<ans;
	return 0;
}

---

### 题解 8：ABC453E Team Division

- 作者：Dtw_（UID 938933）
- 发布时间：2026-04-12 08:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y9e3ej8j

枚举第一组的人数 $x$，此时我们将所有人分成三类：

- 只能在第一组的 $cnt_a$。
- 只能在第二组的 $cnt_b$。
- 两组均可的 $cnt_{ab}$。

考虑需要决策的部分实际上就是两组均可的部分，从中选出 $x - cnt_a$ 分到第一组，方案数为 $cnt_{ab} \choose{x - cnt_a}$，要注意判一下是否合法。

每次重新处理 $cnt$ 太慢了，考虑差分前缀和一下，每次询问 $cnt$ 做到 $O(1)$，总复杂度 $O(n)$。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int,int>
#define fi first
#define se second

const int maxn = 2e5 + 10;
const int mod = 998244353;

int n;
int L[maxn],R[maxn];
int fac[maxn],inv[maxn];
int fa[maxn],fb[maxn],fc[maxn];
int da[maxn],db[maxn],dc[maxn];

int qpow(int a,int b) 
{
    int res = 1;
    while(b)
    {
        if(b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

void init() 
{
    fac[0] = 1;
    for(int i = 1;i < maxn;i++) fac[i] = fac[i - 1] * i % mod;
    inv[maxn - 1] = qpow(fac[maxn - 1],mod - 2);
    for(int i = maxn - 2;i >= 0;i--) inv[i] = inv[i + 1] * (i + 1) % mod;
}

int C(int n,int k) 
{
    if(k < 0 || k > n) return 0;
    return fac[n] * inv[k] % mod * inv[n - k] % mod;
}

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    init();
    cin >> n;
    for(int i = 1;i <= n;i++) cin >> L[i] >> R[i];    
    for(int i = 1;i <= n;i++)
    {
        da[L[i]]++,da[R[i] + 1]--;
        db[n - R[i]]++,db[n - L[i] + 1]--;
        
        int pl = max(L[i],n - R[i]);
        int pr = min(R[i],n - L[i]);
        if(pl <= pr) dc[pl]++,dc[pr + 1]--;
        
    }
    
    for(int x = 1;x <= n;x++)
    {
        fa[x] = fa[x - 1] + da[x];
        fb[x] = fb[x - 1] + db[x];
        fc[x] = fc[x - 1] + dc[x];
    }
    
    int ans = 0;
    for(int x = 1;x < n;x++)
    {
        int ca = fa[x] - fc[x];
        int cb = fb[x] - fc[x];
        int cab = fc[x];
        if(ca < 0 || cb < 0 || cab < 0) continue;
        if(ca > x) continue;
        if(cb > n - x) continue;
        int nd = x - ca;
        if(nd < 0 || nd > cab) continue;
        if(ca + cb + cab != n) continue;
        ans = (ans + C(cab,nd)) % mod;
    }
    cout << ans;
    return 0;
}
```

::::

---

### 题解 9：题解：AT_abc453_e [ABC453E] Team Division

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-04-13 13:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i6n6q4ii

设团队 $A$ 有 $x$ 人，则团队 $B$ 有 $n-x$ 人。

设 $a_x$ 为此时只能在 $A$ 团的人数，$b_x$ 为此时只能在 $B$ 团的人数，$c_x$ 为此时加两个团都行的人数。

显然当 $a_x+b_x+c_x < n$ 时无解，因为此时有人不能加团。

否则此时有 $\binom{c_x}{x-a_x}$ 种方案，即从加两个团都行的 $c_i$ 人中选 $A$ 团剩下的 $x-a_x$ 个名额的方案数。注意 $x-a_x<0$ 或 $c<x-a_x$ 的情况方案数为 $0$。

答案即为所有 $x$ 的方案数之和。

如何求 $a_x,b_x,c_x$？一个人能加 $A$ 团的条件是 $L \le x \le R$，能加 $B$ 团的条件是 $n-R \le x \le n-L$。直接差分求解即可。

[submisson。](https://atcoder.jp/contests/abc453/submissions/74874484)

---

### 题解 10：题解：AT_abc453_e [ABC453E] Team Division

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-04-13 23:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uqgya85m

我们固定了 $A$ 队中的人数之后一共会有三类人，分别是只能放 $A$ 的，只能放 $B$ 的，和 $A$ 与 $B$ 都能去的，这里可以用差分数组维护。（可以通过当前能去 $A$ 队的人数推出 $B$ 队的范围就是 $n - r$ 到 $n - l$）

这个时候我们可以通过容斥原理先判断一下当前情况合不合法，然后就是能去两个队的用组合数分配就好啦。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
int fact[222222], invf[222222];
int fastpow(int a, int b)
{
    int res = 1;
    while (b) {
        if (b & 1) {
            res = (res * a) % mod;
        }
        b >>= 1;
        a = (a * a) % mod;
    }
    return res;
}
void init(int n)
{
    fact[0] = 1;
    for (int i = 1; i <= n + 1; i++) {
        fact[i] = (fact[i - 1] * i) % mod;
    }
    invf[n + 1] = fastpow(fact[n + 1], mod - 2);
    for (int i = n; i >= 0; i--) {
        invf[i] = (invf[i + 1] * (i + 1)) % mod;
    }
    return;
}
int C(int n, int m)
{
    return ((fact[n] * invf[m]) % mod * invf[n - m]) % mod;
}
signed main()
{
    int n;
    cin >> n;
    init(n + 111);
    vector<int> d1(n + 2, 0), d2(n + 2, 0), d3(n + 2, 0);
    for (int i = 0; i < n; i++) {
        int l, r;
        cin >> l >> r;
        d1[l]++;
        d1[r + 1]--;
        d2[n - r]++;
        d2[n - l + 1]--;
        int tpl = max(l, n - r), tpr = min(r, n - l);
        if (tpl <= tpr) {
            d3[tpl]++;
            d3[tpr + 1]--;
        }
    }
    int ans = 0;
    int cnt1 = 0, cnt2 = 0, cnt3 = 0;
    for (int i = 1; i < n; i++) {
        cnt1 += d1[i];
        cnt2 += d2[i];
        cnt3 += d3[i];
        if (cnt1 + cnt2 - cnt3 < n)
            continue;

        int tp = cnt1 - cnt3;
        if (tp <= i && i - tp <= cnt3) {
            ans = (ans + C(cnt3, i - tp)) % mod;
        }
    }
    cout << ans;
    return 0;
}
```

---

### 题解 11：题解：AT_abc453_e [ABC453E] Team Division

- 作者：BennyT（UID 962598）
- 发布时间：2026-04-13 17:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u5jna6dl

# 题解：AT_abc453_e [ABC453E] Team Division

## 思路
首先注意到每个选手的 $L_i,R_i$，只对分完组后有限制，所以可以枚举每个组的数量。

设 $A$ 组有 $p$ 个人，$B$ 组有 $N-p$ 个人，在此分组情况下有 $x$ 个人只能被分到 $A$ 组，有 $y$ 个人只能被分到 $B$ 组，有 $k$ 个人分到两个组都可以。

显然要满足 $x+y+k=N,x+k\ge p,y+k\ge N-p$，则方案数即为将 $k$ 个人中的 $p-x$ 个人分到 $A$ 组，剩下的分到 $B$ 组的方案数，即为 $\dbinom{k}{p-x}$。

暴力枚举组数与统计 $x,y,k$ 时间复杂度为 $O(n^2)$，我们注意到 $[L_i,R_i]$ 是一个连续的区间，所以可以通过前缀和预处理出每个组数对应的 $x,y,k$ 即可优化到 $O(n\log n)$，瓶颈为计算 $\dbinom{k}{p-x}$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mod=998244353;
int n;
struct N{
	int l,r;
}a[200010]; 
ll f[200010];
ll qpow(ll a,ll b){
	ll ans=1;
	for(;b;b>>=1,a=a*a%mod)if(b&1)ans=ans*a%mod;
	return ans;
}
ll C(int n,int m){
	if(n<m)return 0;
	return f[n]*qpow(f[m],mod-2)%mod*qpow(f[n-m],mod-2)%mod;
}
int tl[200010],tr[200010],tk[200010];//前缀和统计x,y,k 
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	f[0]=1;
	cin>>n;
	for(int i=1;i<=n;i++)f[i]=f[i-1]*i%mod;//预处理阶乘 
	for(int i=1;i<=n;i++){
		cin>>a[i].l>>a[i].r;
		if(a[i].r<=n/2){//前缀和预处理x,y,k 
			tl[a[i].l]++;
			tl[a[i].r+1]--;
			if(a[i].r==n/2&&n%2==0){
				tl[a[i].r]--; 
				tk[n/2]++;
			} 
		} 
		else if(a[i].l>n/2){
			tr[n-a[i].r]++;
			tr[n-a[i].l+1]--;
		}
		else{
			int rr=n-a[i].r;
			if(rr<a[i].l){
				tk[a[i].l]++;
				tr[rr]++;
				tr[a[i].l]--;
			}
			else{
				tk[rr]++;
				tl[a[i].l]++;
				tl[rr]--;
			}
		}
	}
	ll ans=0;
	for(int p=1;p<=n/2;p++){
		tl[p]+=tl[p-1];//统计前缀和 
		tr[p]+=tr[p-1];
		tk[p]+=tk[p-1];
		int l=tl[p],r=tr[p],k=tk[p];
		if(l+r+k>=n&&l+k>=p&&r+k>=n-p){
			ans=(ans+C(k,max(p-l,0))*((p==n-p)?1:2)%mod)%mod;//统计答案 
		}
	}
	cout<<ans%mod;
	return 0;
}
```

---

### 题解 12：题解：AT_abc453_e [ABC453E] Team Division

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-04-13 13:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/feyli77u

考虑枚举 $a=|A|$。$|B|=n-a$。

当 $|A|=a$ 时，设 $ca_a$ 表示能进 $A$ 的人数，$cb_a$ 同理，移项一下就是 $n-r\le a\le n-l$。这两个差分即可。


设 $cab_a$ 表示既能进 $A$ 也能进 $B$ 的人数。这个人满足 $\max(n-r,l)\le a\le \min(n-l,r)$。也可以差分解决。

有了这些可以算出必须进入 $A$ 的人数为 $ma_a=ca_a-cab_a$。$mb_a$ 同理。

见下图，**$ca_a,cb_a$ 是整个蓝色和红色**。

![](https://cdn.luogu.com.cn/upload/image_hosting/jlyl6jxx.png)
:::align{center}
（中间的就是 $cab_a$ 喵！）
:::

那么考虑计算组合数。已经选了 $ma_a$ 个（必须选的），还需要选择 $a-ma_a$ 个，这些可以在 $cab_a$ 中选择。

方案数：

$$\binom{cab_a}{a-ma_a}$$

但是我们还要判断是否合法。如果计算出来整个**韦恩图的总和** $\neq n$ 就不合法。计算只需要左边加上中间加上右边就行了，即 $ma_a+cab_a+mb_a$。[斤氏后人](https://www.luogu.com.cn/discuss/1276553)。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=5e5+10,mod=998244353;
int fac[maxn],l[maxn],r[maxn],d[maxn],ca[maxn],cb[maxn],d2[maxn],cab[maxn],d3[maxn];
void init(){
    fac[0]=1;
    for(int i=1;i<maxn;i++)fac[i]=fac[i-1]*i%mod;
}
int qpow(int a,int b){
    if(a==1||b==0)return 1;
    if(b==1)return a;
    int h=qpow(a,b>>1);
    return h*h%mod*(b&1?a:1)%mod;
}
int inv(int x){return qpow(x,mod-2);}
int binom(int n,int m){
    return fac[n]*inv(fac[n-m])%mod*inv(fac[m])%mod;
}
signed main() 
{
    int n;
    // while(1){};
    cin>>n;
    init();
    for(int i=1;i<=n;i++){
        cin>>l[i]>>r[i];
        d[l[i]]++;
        d[r[i]+1]--;
        d2[n-r[i]]++;
        d2[n-l[i]+1]--;
        int L=max(n-r[i],l[i]),R=min(n-l[i],r[i]);
        if(L>R)continue;
        d3[max(n-r[i],l[i])]++;
        d3[min(n,min(n-l[i],r[i])+1)]--;
    }
    for(int i=1;i<=n+1;i++){
        ca[i]=ca[i-1]+d[i];
    }
    for(int i=1;i<=n+1;i++){
        cb[i]=cb[i-1]+d2[i];
    }
    for(int i=1;i<=n+1;i++){
        cab[i]=cab[i-1]+d3[i];
        // cout<<cab[i]<<' ';
    }
    int sum=0;
    for(int a=1;a<n;a++){
        //能a,能b，ab均可
        int mb=cb[a]-cab[a],ma=ca[a]-cab[a];
        if(ma+mb+cab[a]!=n)continue;
        if(cab[a]<a-ma)continue;
        if(cab[a]<0||a-ma<0)continue;
        sum+=binom(cab[a],a-ma);
        sum%=mod;
    }
    cout<<sum;
    return 0;
}

```

复杂度显然是 $O(n)$。

---

### 题解 13：题解：AT_abc453_e [ABC453E] Team Division

- 作者：_yang_yi_bo_（UID 1265919）
- 发布时间：2026-04-14 15:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jthryc1i

申请最唐解法。

枚举 A 中的人数，求出 B 中的人数。

此时我们可以分别求出有多少人多少人既不可以去 A 也不可以去 B，可以去 A，有多少人可以去 B，有多少人既可以去 A 又可以去 B，分别记为 $a_0,a_1,a_2,a_3$。

显然若 $a_0>0$ 则此情况不合法。

只能去 A 的人为 $a_3-a_1$，只能去 B 的人为 $a_3-a_2$，此时我们需要既可以去 A 又可以去 B 中选一些去填补枚举的 A 中缺少的元素，就是一个简单组合数。

本题就只需要求 $a_0,a_1,a_2,a_3$ 就行了。

$a_1,a_2$ 很好求，相当于求有多少个区间不包含一个点。

$a_3$ 要求有多少个区间包含一个区间，注意到被包含的这个区间每次的变化都是 $2$，使用一个类似于莫队的东西就可以了。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
int n, ans;
int l[200005], r[200005];
int prel[200005], prer[200005];
int sufl[200005], sufr[200005];
int fac[200005], invfac[200005];
int qpow(int a, int b, int mod) {
  int ans = 1;
  while (b) {
    if (b & 1) ans *= a, ans %= mod;
    a *= a, a %= mod;
    b >>= 1;
  }
  return ans;
}
int inv(int x) {
  return qpow(x, mod - 2, mod);
}
int getsum(int n, int m) {
  if (m < 0 || m > n) return 0;
  return fac[n] * invfac[m] % mod * invfac[n - m] % mod;
}
struct kkk {
  int l, r, id;
};
vector<kkk> v[200005], V[200005];
bool del[200005];
signed main() {
  ios::sync_with_stdio(false);
  cin.tie(0);
  cout.tie(0);
  cin >> n;
  fac[0] = invfac[0] = 1;
  for (int i = 1; i <= n; i++) fac[i] = fac[i - 1] * i % mod, invfac[i] = inv(fac[i]);
  for (int i = 1; i <= n; i++) {
    cin >> l[i] >> r[i];
    v[l[i]].push_back({l[i], r[i], i});
    V[r[i]].push_back({l[i], r[i], i});
    prel[l[i]]++, prer[r[i]]++;
    sufl[l[i]]++, sufr[r[i]]++;
  }
  int cnt = n;
  for (int i = 1; i <= n; i++) prel[i] += prel[i - 1], prer[i] += prer[i - 1];
  for (int i = n; i >= 1; i--) sufl[i] += sufl[i + 1], sufr[i] += sufr[i + 1];
  for (int i = 1; i <= n; i++) {
    int a = i, b = n - i;
    if (a <= b) {
      for (int j = 0; j < v[a].size(); j++) {
        if (!del[v[a][j].id] && v[a][j].r <= b) {
          cnt--;
          del[v[a][j].id] = 1;
        }
      }
      for (int j = 0; j < V[b].size(); j++) {
        if (!del[V[b][j].id] && V[b][j].l >= a) {
          cnt--;
          del[V[b][j].id] = 1;
        }
      }
    } else {
      for (int j = 0; j < v[b + 1].size(); j++) {
        if (del[v[b + 1][j].id] && v[b + 1][j].r <= a - 1) {
          cnt++;
          del[v[b + 1][j].id] = 1;
        }
      }
      for (int j = 0; j < V[a - 1].size(); j++) {
        if (del[V[a - 1][j].id] && V[a - 1][j].l >= b + 1) {
          cnt++;
          del[V[a - 1][j].id] = 1;
        }
      }
    }
    int sum[4] = {};
    sum[1] = n - prer[a - 1] - sufl[a + 1];
    sum[2] = n - prer[b - 1] - sufl[b + 1];
    sum[3] = n - prer[max(a, b) - 1] - sufl[min(a, b) + 1] + cnt;
    sum[1] -= sum[3], sum[2] -= sum[3];
    sum[0] = n - sum[1] - sum[2] - sum[3];
    if (sum[0] > 0) continue;
    if (a < sum[1] || b < sum[2]) continue;
    ans += getsum(sum[3], a - sum[1]);
    ans %= mod;
  }
  cout << ans;
  return 0;
}
```

---

### 题解 14：题解：AT_abc453_e [ABC453E] Team Division

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-04-14 13:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/albqsosw

# 题意

有 $n$ 个人，分为两个非空且互相区分的组，每个人恰好在一组中，且第 $i$ 个人所在的组有 $l_i\sim r_i$（含）个人，求方案数。

# 做法

组的人数比较难搞，直接枚举第一组有 $i$ 人，这样第二组的人数就是 $n-i$。

此时根据 $i$ 和 $n-i$ 是否在 $[l_i,r_i]$ 里，可将人分为以下四种：

1. 能去第一组，但不能去第二组的。
2. 不能去第一组，但能去第二组的。
3. 两组都能去的。
4. 两组都不能去的。

显然第四种人不能存在，否则第一组有 $i$ 人时无解。

否则，对于第一第二种人，它们所在的组已被唯一确定，不用管。现在只需要考虑第三种人去哪一组。

设第一种人有 $a$ 个，则第三种人去第一组的恰有 $i-a$ 个，设第三种人有 $c$ 个，则结果为 $\operatorname{C}_c^{i-a}$。

最后考虑如何快速求出每种人有几个。注意到这是个二维限制，直接树状数组扫描线即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
#define endl '\n'
using namespace std;
const int N=200005,mod=998244353;
int n,cnt[N],tree[N],fac[N],inv[N],r;
vector<int>g[N],h[N];
map<pr,int>mp;
inline void add(int x,int y){ // 树状数组
	for(;x<=n;x+=x&-x)tree[x]+=y;
}
inline int query(int x){
	int r=0;
	for(;x;x-=x&-x)r+=tree[x];
	return r;
}
inline int calc(int l,int r){ // 获取扫描线结果
	return mp[pr(l,r)];
}
inline int C(int n,int m){ // 组合数
	if(n<m||n<0||m<0)return 0;
	return fac[n]*inv[n-m]%mod*inv[m]%mod;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	fac[0]=1;
	for(int i=1;i<=200000;i++)fac[i]=fac[i-1]*i%mod;
	inv[1]=1;
	for(int i=2;i<=200000;i++)inv[i]=(mod-mod/i)*inv[mod%i]%mod;
	inv[0]=1;
	for(int i=1;i<=200000;i++)(inv[i]*=inv[i-1])%=mod;
	cin>>n;
	for(int i=1;i<=n;i++){ // 离线询问
		int l,r;
		cin>>l>>r;
		g[r].push_back(l);
	}
	for(int i=1;i<n;i++){ // 存储区间
		h[i].push_back(i);
		if(i<=n-i)h[n-i].push_back(i);
	}
	for(int i=n;i>=1;i--){ // 扫描线
		for(auto j:g[i]){
			add(j,1);
		}
		for(auto j:h[i]){
			mp[pr(j,i)]=query(j);
		}
	}
	for(int i=1;i<n;i++){
		int a=calc(i,i),b=calc(n-i,n-i),c=calc(min(i,n-i),max(i,n-i)); // 计算三种人个数
		a-=c;
		b-=c;
		if(a+b+c!=n)continue; // 加起来不等于 n 则存在第四种
		(r+=C(c,i-a))%=mod; // 更新答案
	}
	cout<<r;
	return 0;
}
```
:::

---

### 题解 15：题解：AT_abc453_e [ABC453E] Team Division

- 作者：hame（UID 1417941）
- 发布时间：2026-04-13 15:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hynbqfsr

# 题意

将 $n$ 个数对 $(l_i,r_i)$ 添加至可重集合 $A$ 与 $B$，某一添加方案合法，当且仅当满足如下所有条件：

- 集合 $A$ 与 $B$ 非空。
- 对于 $1 \le i \le n$，数对 $(l_i,r_i)$ 必然属于集合 $A$ 或集合 $B$ 的其中一个集合。
- 设 $(x,y) \in A$，且 $A$ 中的元素个数为 $z$，则 $z \in [x,y]$。

求出所有合法方案数，对 $998244353$ 取模。

# 思路

我们设将 $a$ 个数对划分至 $A$，将 $n-a$ 个数对划分至 $B$，其中 $a \in [1,n-1]$

对于 $1 \le i \le n$，数对 $(l_i,r_i)$ 属于集合 $A$ 时，有 $a \in [l_i,r_i]$；同理，对于 $1 \le i \le n$，数对 $(l_i,r_i)$ 属于集合 $B$ 时，有 $a \in [n-r_i,n-l_i]$。

所以，我们可以将所有数对归类为如下四种情况：

1. $a \in [l_i,r_i]$ 且 $a \notin [n-r_i,n-l_i]$。
2. $a \notin [l_i,r_i]$ 且 $a \in [n-r_i,n-l_i]$。
3. $a \in [l_i,r_i]$ 且 $a \in [n-r_i,n-l_i]$。
4. $a \notin [l_i,r_i]$ 且 $a \notin [n-r_i,n-l_i]$。

若对于任意数对，其被归类于第四种情况，则必然不能合法地将其添加到集合 $A$ 或集合 $B$ 的其中一个集合。

否则，我们设必然在 $A$ 中的数对个数为 $p_1$，必然在 $B$ 中的数对个数为 $p_2$，剩余情况的数对个数为 $p_3$，若 $p_1+p_2-p_3=n$ 且 $p_1-p_3 \le a$，$p_2-p_3 \le n-a$，则将 $a$ 个数对划分至 $A$ 的方案数为 $C_{p_3}^{a-p_1+p_3}$。累加方案数即可。

然后，对于处理区间加，单点查的问题，我们可以采用树状数组或线段树解决（~~虽然是可以用差分水掉~~）。

# 代码

这里展示的是赛后的线段树代码，风格可能不是很理想，~~请原谅~~。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=2e5+34;
const int mo=998244353;
int Pow(int x,int y) 
{
	int ans=1;
	while(y)
	{
		if(y&1) ans=ans*x%mo;
		x=x*x%mo,y>>=1;
	}
	return ans%mo;
}
int tree[MAXN*6][3]; //op=1 表示第一种情况，op=2 表示第二种情况，op=3 表示第三种情况
int lazy[MAXN*6][3],inv[MAXN],fact[MAXN],n,sum;
void Clear()
{
	fact[0]=inv[0]=1;
	for(int i=1;i<=n;i++) fact[i]=fact[i-1]*i%mo,inv[i]=Pow(fact[i],mo-2);
}
int C(int n,int k)
{
	if(k<0||k>n) return 0;
	return fact[n]*inv[k]%mo*inv[n-k]%mo;
}
void pushdown(int x,int l,int r,int op)
{
	if(lazy[x][op])
	{
		int mid=(l+r)/2;
		lazy[x*2][op]+=lazy[x][op],lazy[x*2+1][op]+=lazy[x][op];
		tree[x*2][op]+=(mid-l+1)*lazy[x][op],tree[x*2+1][op]+=(r-mid)*lazy[x][op];
		lazy[x][op]=0;
	}
}
void change(int x,int l,int r,int L,int R,int op)
{
	if(L>R) return;
	if(L<=l&&r<=R) tree[x][op]+=r-l+1,lazy[x][op]++;
	else
	{
		pushdown(x,l,r,op);
		int mid=(l+r)/2;
		if(L<=mid) change(x*2,l,mid,L,R,op);
		if(R>mid) change(x*2+1,mid+1,r,L,R,op);
		tree[x][op]=tree[x*2][op]+tree[x*2+1][op];
	}
}
int lookfor(int x,int l,int r,int tot,int op)
{
	if(l==r) return tree[x][op];
	else
	{
		pushdown(x,l,r,op);
		int mid=(l+r)/2;
		if(tot<=mid) return lookfor(x*2,l,mid,tot,op);
		else return lookfor(x*2+1,mid+1,r,tot,op);
	}
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n,Clear();
	for(int i=1,l,r;i<=n;i++) cin>>l>>r,change(1,1,n,l,r,0),change(1,1,n,n-r,n-l,1),change(1,1,n,max(l,n-r),min(r,n-l),2);
	for(int i=1;i<n;i++)
	{
		int tmp1=lookfor(1,1,n,i,0),tmp2=lookfor(1,1,n,i,1),tmp3=lookfor(1,1,n,i,2);
		if(tmp1+tmp2-tmp3!=n) continue;
		if(tmp1-tmp3<=i&&tmp2-tmp3<=n-i) sum=(sum+C(tmp3,i-tmp1+tmp3))%mo;
	}
	cout<<sum;
	return 0;
}
```

---

### 题解 16：题解：ABC453E Team Division 分队

- 作者：hlw7902（UID 970712）
- 发布时间：2026-04-12 14:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/srdyt69e

[题目](https://www.luogu.com.cn/problem/AT_abc453_e)[传送门](https://atcoder.jp/contests/abc453/tasks/abc453_e)
### 前言
奶龙题。这里提供一种类二维数点的扫描线做法，复杂度为 $\Omicron(N\log N)$。
### 题意
有 $N$ 个人，要把他们**都**分到 $A$ 队或 $B$ 队中的**恰好一队**（两个队里面都至少有 $1$ 个人）。每个人有如下限制：他所在的队伍中，人数至少为 $L_i$，至多为 $R_i$。求分组方案数（对 $998244353$ 取模）。
### 分析
因为每个队的人数在添加过程中容易变化，不好确定，所以考虑枚举 $A$ 队的人数 $x$，则 $B$ 队人数为 $N-x$（这里默认 $i\leq N-x$，因为两个队是对称的），于是就有两个特殊点 $x$ 和 $N-x$。我们考虑每个人对应的区间与这两个点的关系。关系可分为四种：
-  该区间只覆盖了点 $x$，即 $L_i\leq x\leq R_i <N-x$。设其数量为 $cnt_1$。
-  该区间只覆盖了点 $y$，即 $x<L_i\leq N-x\leq R_i$。设其数量为 $cnt_2$。
- 该区间覆盖了两个点，即 $L_i\leq x \leq N-x \leq R_i$。设其数量为 $cnt_3$。
- 该区间没有覆盖任何点，设其数量为 $cnt_4$。

可以发现，情况 $1$ 对应的人只能分到 $A$ 队，情况 $2$ 只能分到 $B$ 队，情况 $3$ 可以分到任意一个队，而情况 $4$ 两队都不行。因此，假如 $cnt_4 \neq0$（即$cnt_1+cnt_2+cnt_3 \ne N$） 或 $cnt_1>x$ 或 $cnt_2>x$，则 $A$ 队选 $x$ 人这个方案**不可行**。

否则考虑怎么计算答案。当前的 $cnt_3$ 个人可以自由分配，而当前 $A$ 队还剩 $x-cnt_1$ 个空位。由于一个人要么分到 $A$ 队，要么分到 $B$ 队，所以可以用组合数计算当前答案。**注意**：
当 $x=N-x$ 时，答案为 $\binom{cnt_3}{cnt_1}$；否则答案为 $2\times \binom{cnt_3}{cnt_1}$（前文默认 $x\leq N-x$，所以对称且不同的方案要算 $2$ 遍）。

对于每个 $x\in [1,\lfloor \frac{N}{2}\rfloor]$，可以运用扫描线思想，通过树状数组或线段树来计算相应的 $cnt_1$，$cnt_2$ 与 $cnt_3$。笔者使用了线段树。组合数预处理阶乘及逆元即可。

时间复杂度 $\Omicron(N\log N)$，可以通过，且效率极高。

附上 AC Code。
### AC Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
int n,ma[N],mb[N],fm[N],tr[N<<2],jc[N],rjc[N];
const int mod=998244353;
struct man{
	int lb,rb;
}a[N];
int quiq(int x,int p){
	int res=1;
	while(p){
		if(p&1)res=res*x%mod;
		x=x*x%mod;p>>=1;
	}return res;
}
void init(){
	jc[0]=1;
	for(int i=1;i<=n;i++)cin>>a[i].lb>>a[i].rb;
	for(int i=1;i<=200001;i++)jc[i]=jc[i-1]*i%mod;
	rjc[200001]=quiq(jc[200001],mod-2);
	for(int i=200000;i>=0;i--)rjc[i]=rjc[i+1]*(i+1)%mod;
}
bool cmp(man aa,man bb){
	return aa.lb<bb.lb;
}
bool cmp2(man aa,man bb){
	return aa.rb<bb.rb;
}
void modify(int l,int r,int x,int pos){
	if(l==r){
		tr[x]++;return;
	}
	int mid=(l+r)>>1;
	if(pos<=mid)modify(l,mid,x<<1,pos);
	else modify(mid+1,r,x<<1|1,pos);
	tr[x]=tr[x<<1]+tr[x<<1|1];
}
int find(int l,int r,int x,int L,int R){
	if(L>R)return 0;
	if(l>=L&&r<=R){
		return tr[x];	
	}
	int mid=(l+r)>>1,res=0;
	if(mid>=L)res+=find(l,mid,x<<1,L,R);
	if(mid<R)res+=find(mid+1,r,x<<1|1,L,R);
	tr[x]=tr[x<<1]+tr[x<<1|1];
	return res; 
}
int C(int u,int d){
	if(u<d)return 0;
	return jc[u]*rjc[d]%mod*rjc[u-d]%mod; 
}
signed main(){
	cin>>n;
	init();
	sort(a+1,a+n+1,cmp);
	int pos=1;
	for(int i=1;i<=n;i++){//扫描线求对应值 
		while(pos<=n&&a[pos].lb<=i){
			modify(1,n,1,a[pos].rb);//把所有左端点小于等于当前i的区间都加进来
			pos++;
		}
		ma[i]=find(1,n,1,i,n-i-1);//cnt1
		fm[i]=find(1,n,1,n-i,n);//cnt3
	}
	memset(tr,0,sizeof tr);
	sort(a+1,a+n+1,cmp2);
	pos=n;
	for(int i=n;i>=1;i--){
		while(pos>=1&&a[pos].rb>=i){
			modify(1,n,1,a[pos].lb);
			pos--;
		}
		mb[i]=find(1,n,1,n-i+1,i);//cnt2
	}
	int ans=0;
	for(int i=1;i<=n/2;i++){
		if(ma[i]+mb[n-i]+fm[i]!=n||ma[i]>i||mb[n-i]>n-i)continue;
		int tmp=C(fm[i],i-ma[i]);
		if(n%2==0&&i==n/2)ans=(ans+tmp)%mod;//注意特判 
		else ans=(ans+tmp*2)%mod;
	}
	cout<<ans;
	return 0;
}


```

---

### 题解 17：题解：AT_abc453_e [ABC453E] Team Division

- 作者：hlb44（UID 1027430）
- 发布时间：2026-04-13 11:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pffhrvuj

我们假设团队 $A$ 有 $x$ 人，那么团队 $B$ 有 $N-x$ 人。

对于每个选手：
- 如果他在 $A$ 团队，则 $x$ 必须满足 $L_i \le x \le R_i$。
- 如果他在 $B$ 团队，则 $x$ 必须满足 $N-R_i \le x \le N-L_i$。

对于 $1 \le x < N$ 的每个 $x$，我们需要检查：
- 是否存在至少一个选手必须加入 $A$。
- 是否存在至少一个选手必须加入 $B$。

为了时间，我们可以使用数组快速统计：
- $a_x$：必须加入 $A$ 的选手数量。
- $b_x$：必须加入 $B$ 的选手数量。
- $d_x$：可以自由选择团队的选手数量（$x$ 同时满足两种条件）。


对于每个 $x$，需要满足：
- $a_x + b_x = N$。
- 团队 $A$ 的实际可选人数范围是 $[oa, oa + u]$，其中（$oa$ 是必须加入 $A$ 的选手数量减去重叠部分，$u$ 是可以自由选择的选手数量。

对于有效 $x$，从 $u$ 个自由选手中选 $x - oa$ 个加入 $A$，其余加入 $B$。

组合数可以用预处理的阶乘和逆元快速计算。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define fo(i,b,e) for(int i=b;i<=e;i++)
#define of(i,b,e) for(int i=b;i>=e;i--)
#define m %mod
const int mod=998244353,N=2e5+10;
int n,l[N],r[N],a[N],b[N],d[N],mul[N],cal[N],ca,cb,cd,ans,lll,rrr,oa,u;
int qpow(int a,int b){int r=1;while(b){if(b&1)r=1ll*r*a%mod;a=1ll*a*a%mod;b>>=1;}return r;}
int C(int n,int k){if(k<0||k>n)return 0;return 1ll*mul[n]*cal[k]m*cal[n-k]m;}
int main(){
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n;
	fo(i,1,n) cin>>l[i]>>r[i];
	fo(i,1,n){
		a[l[i]]++,a[r[i]+1]--,b[n-r[i]]++,b[n-l[i]+1]--,lll=max(l[i],n-r[i]),rrr=min(r[i],n-l[i]);
		if(lll<=rrr) d[lll]++,d[rrr+1]--;
	}
	mul[0]=1;
	fo(i,1,n) mul[i]=1ll*mul[i-1]*i%mod;
	cal[n]=qpow(mul[n],mod-2);
	of(i,n-1,0) cal[i]=1ll*cal[i+1]*(i+1)m;
	fo(x,1,n-1){
		ca+=a[x],cb+=b[x],cd+=d[x],oa=ca-cd,u=cd;
		if(ca+cb-cd==n&&oa<=x&&x<=oa+u) ans=(ans+C(u,x-oa))m;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 18：题解：AT_abc453_e [ABC453E] Team Division

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-04-13 13:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fk439rqb

## 题意简述

给定 $n$ 以及两个序列 $\{l_n\}$ 和 $\{r_n\}$。问有多少种方式可以把 $1 \sim n$ 中的每个数分到集合 $A$ 或 $B$ 中的一个，使得所在集合的元素个数在 $[l_i,r_i]$ 之间且两个集合非空。

## 思路

约束条件只和 $|A|$ 和 $|B|$ 有关，考虑在 $[1,n-1]$ 内枚举 $|A|$（$|B| = n - |A|$）。考虑维护可以加入 $A$ 和 $B$ 的点集合 $A'$ 和 $B'$。

当 $|A|$ 从 $x$ 增加为 $x+1$ 时，“可以加入 $A$”的约束条件从“$l_i \le x$ 且 $r_i \ge x$”变为“$l_i \le x+1$ 且 $r_i \ge x+1$”。对比区间，发现我们只需要考虑在 $A'$ 中添加 $l_i = x+1$ 和删除 $r_i = x$ 的数。

同理当 $|B|$ 从 $x+1$ 减为为 $x$ 时，只需要在 $B'$ 中考虑删除 $l_i = x + 1$ 和添加 $r_i = x$ 的数。

接下来计算答案。

一定选集合 $A$ 的数的数量为 $|A'| - |A' \cap B'|$，为了满足集合 $A$ 内的数的数量，要从 $A' \cap B'$ 中额外选取 $|A| - (|A'| - |A' \cap B'|)$ 个数放入集合 $A$。方案数为 $\binom{|A'|}{A| - (|A'| - |A' \cap B'|)}$。

但是如果有数无法加入 $A$ 和 $B$ 中的任何一个，即 $|A \cup B| \ne n$，那么答案不合法，需要特判跳过。

由于答案只和集合大小有关系，可以开一个数组专门记录每个数可以属于哪些集合，并使用三个变量统计 $A'$、$B'$ 和 $A' \cap B'$ 的元素个数。组合数可以先预处理阶乘以及逆元在 $O(1)$ 之内计算。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll MOD = 998244353;
inline ll fastpow(ll a, ll b) {
  ll res = 1;
  while (b) {
    if (b & 1)
      res = res * a % MOD;
    a = a * a % MOD;
    b >>= 1;
  }
  return res;
}
int n;
ll l[200007];
ll r[200007];
vector<int> lp[200007];
vector<int> rp[200007];
int st[200007]; // 2: A' 1: B' 3: A' 交 B' 0: 无
ll ca, cb, cab;
inline void adda(int idx) {
  if (st[idx] & 2)
    return;
  st[idx] |= 2;
  ca++;
  if (st[idx] == 3)
    cab++;
}
inline void addb(int idx) {
  if (st[idx] & 1)
    return;
  st[idx] |= 1;
  cb++;
  if (st[idx] == 3)
    cab++;
}
inline void dela(int idx) {
  if ((st[idx] & 2) == 0)
    return;
  if (st[idx] == 3)
    cab--;
  st[idx] ^= 2;
  ca--;
}
inline void delb(int idx) {
  if ((st[idx] & 1) == 0)
    return;
  if (st[idx] == 3)
    cab--;
  st[idx] ^= 1;
  cb--;
}
ll fac[200007]; // 阶乘
ll inv[200007]; // 逆元
void init() {
  fac[0] = 1;
  for (int i = 1; i <= n; i++)
    fac[i] = fac[i - 1] * i % MOD;
  inv[n] = fastpow(fac[n], MOD - 2);
  for (int i = n - 1; i >= 0; i--)
    inv[i] = inv[i + 1] * (i + 1) % MOD;
}
inline ll C(ll x, ll y) { // 组合数
  if (y < 0 || y > x)
    return 0;
  return fac[x] * inv[y] % MOD * inv[x - y] % MOD;
}
ll ans = 0;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n;
  init();
  for (int i = 1; i <= n; i++) {
    cin >> l[i] >> r[i];
    lp[l[i]].emplace_back(i);
    rp[r[i]].emplace_back(i);
  }
  for (ll a = 1, b; a < n; a++) {
    b = n - a;
    for (auto idx : lp[a])
      adda(idx);
    for (auto idx : rp[a - 1])
      dela(idx);
    for (auto idx : rp[b])
      addb(idx);
    for (auto idx : lp[b + 1])
      delb(idx);
    // cout << "a = " << a << ", b = " << b << ":\n";
    // for (int i = 1; i <= n; i++)
    //   cout << st[i] << ' ';
    // cout << '\n';
    if (ca + cb - cab != n) // 容斥原理计算 A 并 B 大小
      continue;
    ans = (ans + C(cab, a - ca + cab)) % MOD;
  }
  cout << ans << '\n';
}
```

---

