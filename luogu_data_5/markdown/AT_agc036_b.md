# AT_agc036_b [AGC036B] Do Not Duplicate

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 数论, 图论建模
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc036_b

## 题目描述

有一个长度为 $N \times K$ 的数列 $X=(X_0,X_1,\cdots,X_{N \times K-1})$。数列 $X$ 的元素由长度为 $N$ 的数列 $A=(A_0,A_1,\cdots,A_{N-1})$ 表示，对于所有的 $i,j$（$0 \leq i \leq K-1,\ 0 \leq j \leq N-1$），都有 $X_{i \times N + j}=A_j$。

すぬけさん有一个整数列 $s$。最开始，$s$ 是空的。接下来，すぬけさん将依次对所有 $i=0,1,2,\cdots,N \times K-1$ 执行如下操作：

- 如果 $s$ 不包含 $X_i$：将 $X_i$ 添加到 $s$ 的末尾。
- 如果 $s$ 包含 $X_i$：不断从 $s$ 的末尾删除元素，直到 $s$ 不再包含 $X_i$。注意，此时**不会**把 $X_i$ 添加到末尾。

请你求出所有操作结束后数列 $s$ 的状态。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $K$ $A_0$ $A_1$ $\cdots$ $A_{N-1}$

## 输出格式

请按顺序输出所有操作结束后数列 $s$ 的元素，元素之间用空格分隔。

## 样例

### 样例输入 #1

```text
3 2
1 2 3
```

### 样例输出 #1

```text
2 3
```

### 样例输入 #2

```text
5 10
1 2 3 2 3
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
6 1000000000000
1 1 2 2 3 3
```

### 样例输出 #3

```text

```

### 样例输入 #4

```text
11 97
3 1 4 1 5 9 2 6 5 3 5
```

### 样例输出 #4

```text
9 2 6
```

## 提示

### 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq K \leq 10^{12}$
- $1 \leq A_i \leq 2 \times 10^5$
- 输入的所有值均为整数。

### 样例解释 1

$X=(1,2,3,1,2,3)$。操作如下：

- $i=0$：$s$ 不包含 $1$，将 $1$ 添加到末尾，$s=(1)$。
- $i=1$：$s$ 不包含 $2$，将 $2$ 添加到末尾，$s=(1,2)$。
- $i=2$：$s$ 不包含 $3$，将 $3$ 添加到末尾，$s=(1,2,3)$。
- $i=3$：$s$ 包含 $1$，不断从末尾删除元素，$s$ 变化为 $(1,2,3)\to(1,2)\to(1)\to()$。
- $i=4$：$s$ 不包含 $2$，将 $2$ 添加到末尾，$s=(2)$。
- $i=5$：$s$ 不包含 $3$，将 $3$ 添加到末尾，$s=(2,3)$。

### 样例解释 3

数列 $s$ 也可能为空。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解 AT5145【[AGC036B] Do Not Duplicate】

- 作者：feecle6418（UID 42156）
- 发布时间：2021-03-31 19:25
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/qtvquuxm

预处理出 $nxt_i$ 表示下一个等于 $a_i$ 的位置。

这东西的意义在于，当 $i$ 在栈空时被插入栈后，插入 $nxt_i$ 时栈会再次变空。

因此有一种稍微优秀一点的暴力：

> **暴力** 初始令 $p=1$。每次一直执行 $nxt_p\ \mathrm{mod}\ n+1\to p$，每跨过一次 $n$ 就令 $K$ 减一。假如 $K$ 小于 $5$ 就退出循环，从 $p$ 开始暴力。

假如我们建立有向图，从 $i$ 向 $nxt_i\ \mathrm{mod}\ n+1$ 连边，这个图一定由若干环构成（而不是基环树）。原因：每个点恰有一条入边，一条出边。

因此，设 $d$ 为跳完一次 $1$ 所在的环，跨过 $n$ 的次数，我们可以初始时把 $K$ 对 $d$ 取模，不影响答案。

模了之后，你会发现上面的暴力复杂度就对了，直接跑暴力即可。

复杂度 $O(n)$。代码超好写。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,a[200005],lst[200005],nxt[200005],st[200005],top,is[200005];
ll K;
void Push(int x){
	if(!is[x])st[++top]=x,is[x]=1;
	else {
		while(st[top]!=x)is[st[top--]]=0;
		is[st[top--]]=0;
	}
}
int main(){
	cin>>n>>K;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=n;i>=1;i--)lst[a[i]]=i;
	for(int i=n;i>=1;i--)nxt[i]=lst[a[i]],lst[a[i]]=i;
	int p=1,d=0;
	do {
		int q=nxt[p];
		if(q==n)d++;
		if(q<=p)d++;
		p=q%n+1;
	} while(p!=1);
	K%=d;
	while(K>5){
		int q=nxt[p],w=0;
		if(q==n)w++;
		if(q<=p)w++;
		p=q%n+1,K-=w;
	}
	for(int i=p;i<=n;i++)Push(a[i]);
	for(int j=1;j<K;j++)for(int i=1;i<=n;i++)Push(a[i]);
	for(int i=1;i<=top;i++)cout<<st[i]<<' ';
}
```

---

### 题解 2：AT5145 [AGC036B] Do Not Duplicate 题解

- 作者：Augen_stern（UID 539041）
- 发布时间：2022-07-17 13:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9xvu4kis

## Part 1：题目大意

原题的大概意思是将一个长度为 $n$ 的序列重复 $k$ 次，构成一个大序列，对于每一个数，若之前存在，则删除第一个存在的数的位置至当前位置，否则它当前存在。

## Part 2：分析求解

考虑模拟，但必定超时。

故考虑优化，我们发现，在不超过 $n$ 次内，会会出现空串，我们可将其称作循环节。

#### 所以第一个子问题：求循环节。
我们记原序列为 ${a}$，当前大序列中储存的元素下标为 ${b}$。

我们可以发现，若要删空序列，即当 $a_{b_{start}}=a_{b_{end}}$，所以我们可以找出每一个元素位置的 $next$，表示若 $i$ 为 $i=b_{start}$，则当 $next_{i}=b_{end}$ 时原序列为空。

代码表示为：

```cpp
	for(int i=0;i<n;i++) {
		maxx=max(maxx,a[i]);
		vst[a[i]].push_back(i);
	}
	for(int i=1;i<=maxx;i++) {
		if(vst[i].size()) {
			for(int j=0;j<vst[i].size()-1;j++) {
				next[vst[i][j]]=vst[i][j+1];
			}
			next[vst[i][vst[i].size()-1]]=vst[i][0];
		}
	}
```

然后从 $1$ 开始模拟，以 $\mathcal{O}(n)$ 的速度，计算出循环节，及当每次 $next_{now}\le now$ 时循环节 $+1$。

具体细节如下：

```cpp
	int u=0,num=0,ci=1;
	vis[0]=1;
	while(1) {
		if(next[u]<=u) ci++;
		u=next[u]+1;
		u%=n;
		if(vis[u]) break;
		vis[u]=1;
	} 
```

#### 第二个子问题：暴力求答案

而解决完循环节后，为了使剩下长度不超过 $n$，对于剩下 $max(0,k-1)$ 个复制序列，我们可以直接 $next$ 跳，值得注意的是最后一个原序列的复制序列不能使用 $next$ ，万一跳过了就悲剧了，所以剩下的还是 $\mathcal{O}(n)$ 。

具体代码如下：

```cpp
	if(ci!=0) k%=ci;
	while(1) {
		if(k==0) break;
		if(k==1) {
			//u
			for(int i=u;i<n;i++) {
				if(vs[a[i]]==0) q[++q[0]]=a[i],vs[a[i]]++;
				else {
					while(vs[a[i]]) {
						vs[q[q[0]]]--;
						q[0]--;
					}
				}
			}
			break;
		}
		if(next[u]<=u&&k>1) k--,u=next[u]+1,u%=n;
		else if(k>1) u=next[u]+1;
	}
```
## Part 3：CODE

话说有两的地方还需要注意：
1. ```long long``` 这玩意儿不加，就会像我一样，对着一个 TLE 且 WA ，有时还 RE 的代码疯狂 DEBUG。
2. next 是个神奇的东西，用了要 CE，这边建议直接 ```#define next Next```。

所以：

```cpp
//#pragma GCC optimize(3)
#include<iostream>
#include<cstdio>
#include<cstring>
#include<cmath>
#include<math.h>
#include<algorithm>
#include<queue>
#include<map>
#include<vector>
#define INF 0x7fffffff
#define int long long
#define next Next
using namespace std;
vector<int> vst[2000005];
int n,k,maxx;
int a[2000005],next[2000005],vis[2000005],vs[2000005],q[2000005];
signed main() {
	scanf("%lld%lld",&n,&k);
	for(int i=0;i<n;i++) {
		scanf("%lld",&a[i]);
		maxx=max(maxx,a[i]);
		vst[a[i]].push_back(i);
	}
	for(int i=1;i<=maxx;i++) {
		if(vst[i].size()) {
			for(int j=0;j<vst[i].size()-1;j++) {
				next[vst[i][j]]=vst[i][j+1];
			}
			next[vst[i][vst[i].size()-1]]=vst[i][0];
		}
	}// 计算 next 
	int u=0,num=0,ci=1;
	vis[0]=1;
	while(1) {
		if(next[u]<=u) ci++;
		u=next[u]+1;
		u%=n;
		if(vis[u]) break;
		vis[u]=1;
	}// 循环节 
	if(ci!=0) k%=ci;
	while(1) {
		if(k==0) break;
		if(k==1) {
			//u
			for(int i=u;i<n;i++) {
				if(vs[a[i]]==0) q[++q[0]]=a[i],vs[a[i]]++;
				else {
					while(vs[a[i]]) {
						vs[q[q[0]]]--;
						q[0]--;
					}
				}
			}
			break;
		}// 最后一个不能跳 
		if(next[u]<=u&&k>1) k--,u=next[u]+1,u%=n;
		else if(k>1) u=next[u]+1;
	}
	for(int i=1;i<=q[0];i++) {
		printf("%lld ",q[i]);
	}
	return 0;
}
```

---

### 题解 3：题解：AT_agc036_b [AGC036B] Do Not Duplicate

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-11-14 16:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gc11ks2y

看到删除操作就可以往这么一个方向上去想了：

> 设 $nxt_i$ 代表如果从 $i$ 开始插入，之后环形插入，第一次出现删空**之后**再往 $s$ 里面加数，加入的第一个数的位置。
>
> （这里的位置可能会 $>n$，因为我们在记录位置的同时要记录是第几次走到这里，这样才能应对 $k$ 轮的变化）

之后直接暴力跳下一个位置。通过打表可以发现通过跳跃位置作为边建出的图是若干个环，因为每一个点都有正好一个入度、一个出度。

通过周期缩环的方式将 $k$ 次循环操作改为 $\le n+1$ 次操作。因为周期长度必然 $\le n+1$。紧接着在环上的每一个点暴力跳跃，直到即将超过 $n\times k$ 步。此时还剩下 $\le n$ 步，裸暴力跳跃即可。

时间复杂度为 $O(n)$，但未完全理解就会觉得它很抽象。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
}
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48); 
} 
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
//找从 1 开始的循环节 
const int N=1e6+15;
int n,m,k;
int a[N]; 
int nxt[N];
int nxt_sum[N];	//按数值划分的 nxt  

int lst[N];
int stk[N];
int stk_idx;
#undef int
int main(){
	#define int long long
	n=read(),k=read(),m=n*k;
	for(int i=1;i<=n;i++){
		a[i]=a[i+n]=a[i+2*n]=read();
	}
	//在 long long 范围内 大多数内容都是能够去完成的！ 
	for(int i=3*n;i>=1;i--){
		nxt[i]=nxt_sum[a[i]]+1;
		nxt_sum[a[i]]=i;	//代表未来它会出现的位置 
		//实际上要对环进行各种改造 
	}
//	for(int i=1;i<=n;i++){
//		cout<<nxt[i]<<' ';
//	} 
//	cout<<endl;
	int now=1;
	int circle=0;	//代表一个经过点的环长  
	int circle_=0;	//环长 但是要除以数组长度  
	do{
		circle+=nxt[now]-now;
//		cout<<'$'<<circle<<endl;
		now=nxt[now];
		while(now>n)	now-=n;
//		cout<<'$'<<circle<<' '<<now<<endl; 
	}while(now!=1);
//	return 0;
//	cout<<circle<<endl;
	circle_=circle/n;
//	cout<<'&'<<circle<<' '<<circle_<<endl;
	k%=circle_;	//大幅减小环的数目！
//	cout<<'*'<<k<<endl;
	m=n*k;	//距离终点还有最后 m 步！！！！！
	int m1=m;
	now=1;//！！！！！ 
	while(1){
		if(m<nxt[now]-now)	break;	//在这里把它弹出！
		m-=nxt[now]-now;
		now=nxt[now];	//继续跳上去！  
		while(now>n)	now-=n;
//		if(now==1)	break; 
	} 
//	m=m1-m;
//	m1%=m; 
//	return 0;
//	cout<<m<<endl; 
	for(int i=m;i>=1;i--){
		int now=n-i+1;
		now=a[now];
		int lst_=lst[now];
//		cout<<'#'<<now<<' '<<lst_<<endl; 
		if(lst_!=0&&lst_<=stk_idx){
//			cout<<"谭总的世界-017"<<endl; 
			for(int j=lst_;j<=stk_idx;j++){
				lst[stk[j]]=0;
			}
			stk_idx=lst_-1;
		}
		else{
			stk_idx++;
			stk[stk_idx]=now;
			lst[now]=stk_idx;
		}
		
//		cout<<'^'<<stk_idx<<endl;
//		cout<<endl;
	}
	for(int i=1;i<=stk_idx;i++){
		write1(stk[i]);
	}
	putchar('\n');
	return 0;
} //一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```

---

### 题解 4：[AGC036B] Do Not Duplicate 题解

- 作者：StrSeeker（UID 623219）
- 发布时间：2023-12-23 16:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/br5kw9yg

原题的大概意思是将一个长度为 $n$ 的序列重复 $k$ 次，构成一个大序列，对于每一个数，若之前存在，则删除第一个存在的数的位置至当前位置，否则将它加入序列尾端。

模拟必定超时，故考虑优化，发现在不超过 $n+1$ 次操作内，一定会出现重复，我们可将其称作循环节。

开栈存序列，如果当前栈内第一个元素为 $x$，则下一次栈空即为下一次遇到 $x$。所以预处理出每个 $a_i$ 下一个和它相同的位置，假设为 $j$，那么可将 $i$ 向 $j+1$ 连边，即下次栈首元素为 $a_{j+1}$。

### 题解 1

倍增从每个元素出发跳了 $2^i$ 步之后所在位置，直至超过 $n \times k$。从 $a_1$ 开始考虑每个元素，跳若干步直到还差一步超过 $n \times k$。记当前位置为 $a_i$，若 $i\lt nk$，输出这个元素，然后考虑 $a_{i+1}$，重复上述过程。

复杂度：$O(n\log(nk))$。

### 题解 2

可以证明最后连出的一定是若干个环而不是基环内向树，因为每个点有唯一出边且有唯一入边。

也就是说 $1$ 一定可以走回 $1$，一定存在循环节，环长度最大是 $n$，而对于 $k$ 来说，循环节长度最大为 $n+1$。

所以在环上暴力跑出循环节，将 $k$ 对循环节长度取模后，剩下的在环上暴力跑，多出来的一点也暴力跑就好。

复杂度：$O(n)$。

代码仅供参考。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define N 1050500
int lst[N],nxt[N],a[N],top,sta[N],cnt[N],n,k;
void insert(int x){
    if(cnt[x]){
        while(cnt[x])cnt[sta[top--]]--;
    }
    else cnt[sta[++top]=x]++;
}
signed main(){
    ios::sync_with_stdio(false);
    cin>>n>>k;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=n;i;--i)lst[a[i]]=i;
    for(int i=n;i;--i)nxt[i]=lst[a[i]],lst[a[i]]=i;
    int now=1,cnt=0;
    do{
        int ver=nxt[now];
        if(ver==n)++cnt;
        if(now>=ver)++cnt;
        now=ver%n+1;
    }while(now!=1);
    k%=cnt;
    while(k>2)
    {
        int ver=nxt[now];
        if(ver==n)--k;
        if(now>=ver)--k;
        now=ver%n+1;
    }
    for(int i=now;i<=n;i++)insert(a[i]); 
    for(int c=1;c<k;c++)for(int i=1;i<=n;i++)insert(a[i]);
    for(int i=1;i<=top;i++)cout<<sta[i]<<" ";
} 
```

---

### 题解 5：Atcoder AGC036B

- 作者：Klsw（UID 565256）
- 发布时间：2023-12-23 13:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hggylc2m

- 预处理：$nxt_i$ 表示 $a_i$ 之后的第一个等于 $a_i$ 的值的位置。
- 找环：先定义 $x=1$，循环 $y=nxt_i$，当 $y$ 大于 $n$ 或小于等于 $x$ 时，就说明跳到了下一次发送的沝沝，$d$ 加一，然后更新 $x$ 为 $y\bmod n+1$，直到 $x$ 回到 $1$，退出循环，$d$ 就是循环节的长度。
- 模拟：将 $k$ 模掉 $d$，剩下的接着 $x$ 模拟就行了。

Code:
```cpp
#include<bits/stdc++.h>
using namespace std;
#define MAXN 200005
int n,a[MAXN],nxt[MAXN],last[MAXN];
long long m;
bool f[MAXN];
stack<int> st,sta;
vector<vector<int> > v;
vector<int> x,ans;
int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=n;i>=1;i--)last[a[i]]=i;
	for(int i=n;i>=1;i--)nxt[i]=last[a[i]],last[a[i]]=i;
	int x=1,y,d=0;
	while(1){
		y=nxt[x];
		if(y==n)d++;
		if(y<=x)d++;
		x=y%n+1;
		if(x==1)break;
	}
	m%=d;
	while(m>5){
		d=0,y=nxt[x];
		if(y==n)d++;
		if(y<=x)d++;
		x=y%n+1;
		m-=d;
	}
	for(int i=x;i<=n&&m;i++){
		if(f[a[i]]){
			f[a[i]]=0;
			while(!st.empty()&&st.top()!=a[i])f[st.top()]=0,st.pop();
			st.pop();
		}else{
			f[a[i]]=1;
			st.push(a[i]);
		}
	}
	while(m&&--m){
		for(int i=1;i<=n;i++){
			if(f[a[i]]){
				f[a[i]]=0;
				while(!st.empty()&&st.top()!=a[i])f[st.top()]=0,st.pop();
				st.pop();
			}else{
				f[a[i]]=1;
				st.push(a[i]);
			}
		}
	}
	while(!st.empty())sta.push(st.top()),st.pop();
	while(!sta.empty())cout<<sta.top()<<' ',sta.pop();
	return 0;
}
```

---

### 题解 6：AGC036B Do Not Duplicate 题解

- 作者：#SUSPENDED#（UID 718184）
- 发布时间：2023-12-25 08:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1ug5hgmf

### 题目大意
将一个长度为 $n$ 的序列重复 $k$ 次，构成一个大序列，对于每一个数，若之前存在，则删除第一个存在的数的位置至当前位置，否则将它加入序列尾端。

### 题解
我们发现：在不超过 $n+1$ 次操作内，一定会出现重复，我们可将其称作循环节。

如果当前栈内第一个元素为 $x$，则下一次栈空即为下一次遇到 $x$。所以预处理出每个 $a_i$ 下一个和它相同的位置，假设为 $j$，那么可将 $i$ 向 $j+1$ 连边，即下次栈首元素为 $a_j+1$。

可以证明最后连出的一定是若干个环而不是基环内向树，因为每个点有唯一出边且有唯一入边。

也就是说 $1$ 一定可以走回 $1$，一定存在循环节，环长度最大是 $n$，而对于 $k$ 来说，循环节长度最大为 $n+1$。

所以在环上暴力跑出循环节，将 $k$ 对于循环节长度取余后，剩下的在环上暴力跑，多出来的一点也暴力跑就好。

复杂度： $O(n)$。

### AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
vector<long long> v[2000005];
long long n,k,maxn;
long long a[2000005],b[2000005],c[2000005],p[2000005],q[2000005];
void check(long long x){
	for(long long i=x;i<n;i++){
		if(p[a[i]]==0){
			q[++q[0]]=a[i];
			p[a[i]]++;
		}
		else{
			while(p[a[i]]){      
				p[q[q[0]]]--;
				q[0]--;
			}
		}
	}
} 
int main(){
	cin>>n>>k;
	for(long long i=0;i<n;i++){
		cin>>a[i];
		maxn=max(maxn,a[i]);
		v[a[i]].push_back(i);
	}
	for(long long i=1;i<=maxn;i++){
		if(v[i].size()){
			for(long long j=0;j<v[i].size()-1;j++){
				b[v[i][j]]=v[i][j+1];
			}
			b[v[i][v[i].size()-1]]=v[i][0];
		}
	}
	long long u=0,s=1;
	c[0]=1;
	while(1){
		if(b[u]<=u)s++;
		u=(b[u]+1)%n;
		if(c[u])break;
		c[u]=1;
	}
	if(s!=0)k%=s;
	while(1){
		if(!k)break;
		if(k==1){
			check(u);
			break;
		}
		if(b[u]<=u&&k>1){
			k--;
			u=(b[u]+1)%n;
		}
		else if(k>1)u=b[u]+1;
	}
	for(long long i=1;i<=q[0];i++)cout<<q[i]<<" ";
	return 0;
}
```

---

