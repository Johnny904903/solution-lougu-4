# AT_arc154_c [ARC154C] Roller

- 难度：提高+/省选−（difficulty=4）
- 标签：数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc154_c

## 题目描述

给定两个长度为 $N$ 的正整数序列 $A=(A_1,A_2,\dots,A_N)$ 和 $B=(B_1,B_2,\dots,B_N)$。

你可以任意次数（也可以不进行操作）重复以下操作：

- 选择一个满足 $1\le i\le N$ 的整数 $i$，将 $A_i$ 替换为 $A_{i+1}$。

其中，$A_{N+1}$ 视为 $A_1$。

请判断是否可以通过若干次操作将 $A$ 变为 $B$。

有 $T$ 组测试数据，请分别输出每组的答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据格式如下：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$ $B_1$ $B_2$ $\dots$ $B_N$

## 输出格式

输出 $T$ 行。第 $i$ 行输出第 $i$ 个测试用例的答案。如果可以将 $A$ 变为 $B$，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
3
2
1 2
2 2
4
2 3 1 1
2 1 1 2
2
1 1
2 2
```

### 样例输出 #1

```text
Yes
Yes
No
```

## 提示

### 限制条件

- $1\le T\le 5000$
- $1\le N\le 5000$
- $1\le A_i,B_i\le N$
- 所有测试用例中 $N$ 的总和不超过 $5000$。

### 样例解释 1

对于第 $1$ 个测试用例，可以如下操作将 $A$ 变为 $B$：
- 选择 $i=1$，将 $A_1$ 替换为 $A_2$，此时 $A=(2,2)$。

对于第 $2$ 个测试用例，可以如下操作将 $A$ 变为 $B$：
- 选择 $i=4$，将 $A_4$ 替换为 $A_1$，此时 $A=(2,3,1,2)$。
- 选择 $i=2$，将 $A_2$ 替换为 $A_3$，此时 $A=(2,1,1,2)$。

对于第 $3$ 个测试用例，无论如何操作，都无法将 $A$ 变为 $B$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：ARC154C

- 作者：Daidly（UID 271736）
- 发布时间：2023-01-24 23:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/sertgtnn

# 题意

$t$ 组数据，每组给出 $n$ 和长度为 $n$ 的两个序列 $a,b$。定义一次操作为将 $a_{i}$ 赋值为 $a_{i+1}$，特别的，$a_{n+1}=a_1$。问 $a$ 是否能操作到 $b$。

# 题解

考虑将相邻的相同值合并成一个值，那么整个环形序列就分成了若干块。每次操作都可以将两个相邻块的边界左移，之后可能左边的块会消失，也可能只是大小缩短。抽象出以上是此题的难点。

显然这个块长是可以动态调整的，但是相对位置不能改变，也就是说，$a$ 能变到 $b$ 的充要条件是：压缩过的 $b$ 是压缩过的 $a$ 的环形从某一点断开后的子序列。

我们考虑能从某一点断开的条件是什么？需要一个无关紧要的点，它可以是在 $a$ 中而不在 $b$ 中的值，可以是 $a$ 中该值段数多余 $b$ 中的，也可以是相邻的相同值。冷静一下，可以发现相邻相同值的范围很广，只需要判断无相邻不同的情况即可。

当 $a$ 所有块长度均为 $1$，只需要判断 $a,b$ 是否完全相同。其余情况 $a$ 都可以环形旋转块，枚举起点判断是否是子序列就行了。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long 

inline int read(){
	int x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c<='9'&&c>='0'){
		x=(x<<1)+(x<<3)+(c^48);
		c=getchar();
	}
	return x*f;
}

void print(int x){
	if(x<0)putchar('-'),x=-x;
	if(x>9)print(x/10);
	putchar(x%10^48);
}

const int N=5e3+5;
int n,a[N<<1],b[N],ta[N],tb[N],na,nb,Ta[N],Tb[N];

bool solve(){
	n=read(),na=nb=0;
	for(int i=1;i<=n;++i)a[i]=a[i+n]=read();
	for(int i=1;i<=n;++i)b[i]=read();
	for(int i=1;i<=n;++i)if(a[i]!=a[i%n+1])ta[++na]=a[i];
	for(int i=1;i<=n;++i)if(b[i]!=b[i%n+1])tb[++nb]=b[i];
	if(!na)ta[++na]=a[1];
	if(!nb)tb[++nb]=b[1];
	if(na==n&&nb==n){
		for(int i=1;i<=n;++i)if(a[i]!=b[i])return 0;
		return 1;
	}
	for(int i=1;i<=na;++i){
		int pos=1;
		for(int j=0;j<na;++j)if(ta[(i+j)%na?(i+j)%na:na]==tb[pos])pos++;
		if(pos>nb)return 1;
	}
	return 0;
}

signed main(){
	int tt=read();
	while(tt--)puts(solve()?"Yes":"No");
	return 0;
}
```

---

### 题解 2：ARC154C 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-06-23 23:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tn0did4a

被这题干爆了![](//图.tk/6)

考虑把 $a, b$ 两个环，值相等的元素压缩成一块。这样一次操作就是，选择两个相邻的块，把左边块长度减 $1$，右边块长度加 $1$。

特判 $a, b$ 所有块长都是 $1$ 的情况，这种情况不能操作。

排除掉上面的情况，我们断言：有解的充要条件是，存在某一种 $a$ 的顺序，使得 $b$ 是它的子序列。

充分性：因为存在长度 $> 1$ 的块，所以块的位置可以随意移动，只要保持相对位置不变即可。

必要性：考虑证明它的逆否命题。如果不是子序列，那 $a$ 不可能凭空中间冒出一个块使得有解，因为只能扩充或压缩块。

然后这个东西朴素 $O(n^2)$ 判定即可。

[code](https://atcoder.jp/contests/arc154/submissions/42874503)

---

### 题解 3：题解：AT_arc154_c [ARC154C] Roller

- 作者：xiaoshu_ci（UID 1371808）
- 发布时间：2026-05-14 22:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5po8tv16

# [题目传送门](https://www.luogu.com.cn/problem/AT_arc154_c)

我们可以先将数组 $a$ 和数组 $b$ 压缩一下，简而言之，就是把数组 $a$ 和数组 $b$ 的连续相同的数字压缩成一个数字，压缩完后对应 $a\_$ 和 $b\_$。

然后，我们看一下是否相等，若 $a\_$ 和 $b\_$ 完全相等，那么就是一样的，直接输出 `Yes` 即可。

然后，我们让我们的 $a\_$ 的任意的一个数字等于 $b\_$ 的首个数字，从 $a\_$ 的哪个数字开始（即是当第 $1$ 个位置）后面的“串”必须是包含 `b_` 的，若是的话，那就输出 `Yes`。

如果都不满足，就输出 `No`。

:::info[代码]{close}
```cpp
#include "bits/stdc++.h"
#pragma GCC diagnostic ignored "-Wunused-variable"
#define Main signed main
#define ios_ return 0;                      \
ios_base::sync_with_stdio(0);	            \
ios::sync_with_stdio(0);					\
const char endl = '\n';						\
cin.tie(nullptr);							\
cout.tie(nullptr);

using namespace std;

int t;
int n;
int a[5010] = { };
int b[5010] = { };

vector <int> a_;
vector <int> b_;

void solve() {
	ios_;

	a_.clear();
	b_.clear();

	cin >> n;
	for(int i = 1; i <= n; i++) {
		cin >> a[i];
	}
	for(int i = 1; i <= n; i++) {
		cin >> b[i];
	}

	int f = 1;
	for(int i = 1; i <= n; i++) {
		if(a[i] != b[i]) {
			f = 0;
			break;
		}
	}

	if(f == 1) {
		cout << "Yes" << endl;
		return;
	}

	for(int i = 1; i < n; i++) {
		if(a[i] != a[i + 1]) {
			a_.push_back(a[i]);
		}
	}
	if(a[n] != a[1]) {
		a_.push_back(a[n]);
	}

	for(int i = 1; i < n; i++) {
		if(b[i] != b[i + 1]) {
			b_.push_back(b[i]);
		}
	}
	if(b[n] != b[1]) {
		b_.push_back(b[n]);
	}

	if(a_.size() == 0) {
		a_.push_back(a[1]);
	}
	if(b_.size() == 0) {
		b_.push_back(b[1]);
	}

//	除此之外，还有一些特例需要判断，比如，两个数组都是一样的数字且只有一个数字
	if(a_.size() == b_.size() && a_.size() == n) {
		int f2 = 1;

		for(int i = 0; i < a_.size(); i++) {
			if(a_[i] != b_[i]) {
				f2 = 0;
				break;
			}
		}

		if(f2 == 1) {
			cout << "Yes" << endl;
			return;
		} else {
			cout << "No" << endl;
			return;
		}
	}

	int i = 0;
	int j = 0;

	int f1;


	while(i < a_.size()) {
		//首先找第一个对应匹配的位置
		
		while(i < a_.size() && a_[i] != b_[j]) {
			i++;
		}

		if(i == a_.size()) {
			cout << "No" << endl;
			return;
		}

		//接着判断是否存在子序列
		f1 = 1;
		int ki, kj;
		for(ki = i, kj = j; (ki < i + a_.size()) && (kj < b_.size());) {
			if(a_[ki % a_.size()] != b_[kj]) {
				ki++;
			} else {
				ki++;
				kj++;
			}
		}

		//最后，我们判断一下是否匹配完了
		if(kj > (b_.size() - 1)) {
			cout << "Yes" << endl;
			return;
		}

		i++;
	}

	cout << "No" << endl;

	return;
}

Main() {
	ios_;

	cin >> t;
	while(t--) {
		solve();
	}

	return 0;
}
```
:::

---

### 题解 4：题解：AT_arc154_c [ARC154C] Roller

- 作者：Fire_flys（UID 803348）
- 发布时间：2025-04-25 20:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hib6879

注意到题目要求，我们可以将数列变成一个个块，将连续的数字压缩成一个块。将两个数组进行处理后，分两种情况。一种就是两个数组的块数都与数组元素个数相同，那么就判断是否完全符合，如果不是就表示不能。其他情况就可以将要变的数组与目标数组进行匹配，如果匹配中能找到目标数组压缩后的所有块，就代表可以变成目标数组，否则就不行。最后要注意题目要求破环为链就行了。具体的实现都写在注释里了。
```
#include<bits/stdc++.h>
using namespace std;
const int N=5010;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int T;cin>>T;
	while(T--){
		int n,cnt1=0,cnt2=0;cin>>n;
		bool f=true;
		int a[N],b[N],ka[N],kb[N];//ka,kb表示这一块的数是多少 
		for(int i=1;i<=n;i++)cin>>a[i];
		for(int i=1;i<=n;i++)cin>>b[i];
		for(int i=1;i<=n;i++){
			if(a[i]!=a[i%n+1]){
				cnt1++;
				ka[cnt1]=a[i];
			}
			if(b[i]!=b[i%n+1]){
				cnt2++;
				kb[cnt2]=b[i];
			}
		}
		if(cnt1==0)ka[++cnt1]=a[1];//一共只有一个块
		if(cnt2==0)kb[++cnt2]=b[1]; 
		if(cnt1==n&&cnt2==n){//都相同，就去找是不是完全符合，不是就不能变成b序列 
			for(int i=1;i<=n;i++){
				if(a[i]!=b[i]){
					f=false;
					break;
				}
			}
			if(f==false)cout<<"No\n";
			else cout<<"Yes\n";
			continue;
		}
		for(int i=1;i<=cnt1;i++){
			int now=1;//kb数组匹配指针 
			for(int j=0;j<cnt1;j++){
				int t=(i+j)%cnt1;
				if(t==0)t=cnt1; 
				if(ka[t]==kb[now])now++;//匹配成功，kb数组指针加1 
			}
			if(now>cnt2){
				f=false;
				break;
			} 
		}
		if(f==false)cout<<"Yes\n";
		else cout<<"No\n";
	}
	return 0;
}

```

---

### 题解 5：AT_arc154_c

- 作者：Eirikr_（UID 562423）
- 发布时间：2023-07-25 16:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ot6qtgnw

# [ARC154C] Roller

## 题面翻译

$t\ (1\ \le\ T\ \le\ 5000)$ 组数据，每组给出 $n$ 和长度为 $n$ 的两个序列 $a,b\ (1\ \le\ A_i,B_i\ \le\ N)$。定义一次操作为将 $a_{i}$ 赋值为 $a_{i+1}$，特别的，$a_{n+1}=a_1$。问 $a$ 是否能操作到 $b$。

## 思路

初看本题，模拟不行，那么就去找它的数学规律。

我们从序列 $a$ 中所含有的数字种类（不考虑数字的数量）来分类讨论：

- $a$ 中缺少 $b$ 中的任意数字。

毋庸置疑，这种情况下 $a$ 无法操作到 $b$。

- $a$ 中有 $b$ 中的任何数字且有 $b$ 中没有的数字

这种情况我们把多余的数字看成空白即可，因为我们很容易就可以将 $a$ 进行操作，使得 $a$ 变成下面这种情况。

- $a$ 中含有的数字恰好与 $b$ 中的数字相同。

这种情况我们需要着重考虑。

首先观察题目：$a_{i}$ 可以赋值为 $a_{i+1}$，$a_{n+1}=a_1$，很明显是一个环形结构。

我们不考虑每个数字的数量，只考虑每种数字与其他数字的相对位置。经过证明，我们得出：如果 $a$ 中每种数字与其他数字的相对位置与 $b$ 中每种数字与其他数字的相对位置相同，则能。反之则不能。

这一点也很好证明。

如果 $a$ 与 $b$ 初始状态就相同，那么 ~~结案~~ 肯定能操作。

如果 $a$ 与 $b$ 初始状态不同且每种数字与其他数字的相对位置在 $a$ 和 $b$ 中均相同，那么就肯定有数字多了，有数字少了。那么我们就可以让多了的数字（我们假定它为 $i$）后面的数字“侵占”$i$ 的位置，让 $i$ 的数量与 $b$ 中 $i$ 的数量相同，然后不断重复这个操作。这个操作就像推箱子，$i$ 多了，多出来的位置就相当于空位，有空位我们就可以慢慢地、一步一步的把箱子往前移，直到变成 $b$。

如果存在 $a$ 中某种数字与其他数字的相对位置与 $b$ 中的不同的情况，那么经过模拟，我们发现，除非让某些（种）数字全部消失，否则不可能让相对位置变成正确的。

例如 $[a_1,b_1,b_2,c_1,d_1,d_2,d_3,e_1,e_2]$序列中，我们要让数字 $b$ 出现在 $d$ 后面，考虑环形结构，我们就要覆盖 $a_1,e_2,e_1$ 这三个数字才行。如果这些数字是 $b$ 中没有的，那么可以进行操作。但是这种情况（即“$a$ 中含有的数字恰好与 $b$ 中的数字相同”）保证每种数字都有用，那么就不能进行操作了。

## 代码实现

我们将 $a$ 复制一遍接在 $a$ 末尾（这是处理环形问题的基本套路了）。把 $a$，$b$ 去重储存在数组 $ta,tb$ 中。注意，如果原数组的首位字符相同，则忽略末尾的数字。

首先判断是否“ $a$ 中缺少 $b$ 中的任意数字”。若否，则继续，去掉 $a$ 中多余的数字（即 $b$ 中没有的数字种类），枚举环 $a$ 的起点，与 $b$ 进行逐一比对。

如果满足要求，我们还需要检查一下 $a$ 中每种数字的个数。若每一种数字都只有一个，但位置和 $b$ 却是错位的，这种情况也不能操作（就相当于推箱子时缺少了最初的空位）。

## Code

```C++
/*////////ACACACACACACAC///////////
       . Coding by Ntsc .
       . ToFind Chargcy .
       . Prove Yourself .
/*////////ACACACACACACAC///////////

#include<bits/stdc++.h>
#define ll long long
#define db double
#define rtn return
#define i1n int i=1;i<=n;i++
#define in1 int i=n;i>=1;i--
using namespace std;

const int N=2e5+5;
const int M=1e5;
const int Mod=1e5;
const int INF=1e5;

int t,n,a[N],b[N],ta[N],flg,tb[N];

bool judge(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)scanf("%d",&a[i]),a[i+n]=a[i];
	for(int i=1;i<=n;i++)scanf("%d",&b[i]);
	int na=0,nb=0;//记录去重后的数字个数
	for(int i=1;i<=n;i++)if(a[i]!=a[i%n+1])ta[++na]=a[i];//去重并处理环形
	for(int i=1;i<=n;i++)if(b[i]!=b[i%n+1])tb[++nb]=b[i];
	if(!na)ta[++na]=a[1];
	if(!nb)tb[++nb]=b[1];
	if(na==n&&nb==n){//说明每个数字都恰好只有一个(特判:每一种数字都只有一个，但位置和b却是错位的)
		for(int i=1;i<=n;i++)
			if(a[i]!=b[i])return 0;
		return 1;
	}
	for(int i=1;i<=na;i++){
		int idb=1;
		for(int j=0;j<na;j++){
			int ida;
			if((i+j)%na)ida=(i+j)%na;//处理环形
			else ida=na;	
			if(ta[ida]==tb[idb])idb++;
		}
		if(idb>nb)return 1;
	}
	return 0;
		
}

signed main(){
	cin>>t;
	while(t--){
		if(!judge())cout<<"No\n";
		else cout<<"Yes\n";
	}
	return 0;
}

```

---

### 题解 6：ARC154C 题解

- 作者：e4fsrc2e4fsrc2（UID 749743）
- 发布时间：2023-05-27 20:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jfm4qy8z

## [ARC154C Roller](https://www.luogu.com.cn/problem/AT_arc154_c)
## 题目翻译
给定两个长度为 $N$ 的序列:

$A:A_1,A_2,A_3,\cdots,A_N\quad B:B_1,B_2,B_3,\cdots,B_N$。

你可以执行以下操作（包括 $0$ 次）：选择一个整数 $i(1\le i\le n)$，然后令 $A_i=A_{i+1}$，特别的，令 $A_{n+1}=A_1$。

请问是否可以将 $A$ 序列变成 $B$ 序列。
## 思路分析
变化数 $A_i$ 相当于在 $A_i$ 的后面添加一个序列中有的数。

对于第 $i$ 到第 $j$ 个数（设这几个数均相等）来说，我们可以把这几个连续的数变成一样的数，所以把这一串数当成一个数来看。

所以，我们可以将序列 $A$ 的 $N$ 个数变成，一串长度为 $\verb|cnt1|$ 的序列 $\verb|x1|$。同理，序列 $B$ 就可以变成长度为 $\verb|cnt2|$ 的序列 $\verb|x2|$。

$1$.若这两串数的长度均为 $N$，那么就直接比较这两串数的每一位是否相等，相等就输出 $\verb|Yes|$，否则输出 $\verb|No|$。

$2$.如果这两串数的长度不相等，那么判断 $\verb|x2|$ 是否为 $\verb|x1|$ 的子序列即可。
## AC 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
#define R register int
using namespace std;
const int N=5e3+2;
int a[N],b[N],n,t;
int c1,c2,v1[N],v2[N];
void init(){c1=c2=0;}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>t;
    while(t--){
        cin>>n;init();
        for(R i=1,x; i<=n; i++)cin>>a[i];a[n+1]=a[1];
        for(R i=1,x; i<=n; i++)cin>>b[i];b[n+1]=b[1];
		for(R i=1; i<=n; i++)if(a[i]!=a[i+1])v1[++c1]=a[i];
		for(R i=1; i<=n; i++)if(b[i]!=b[i+1])v2[++c2]=b[i];
		if(!c1)v1[++c1]=a[1];if(!c2)v2[++c2]=b[1];
		bool f=0;
        if(c1==n&&c2==n){
        	f=1;
        	for(R i=1; i<=n; i++)
				if(a[i]!=b[i]){f=0;break;}
		}else for(R i=1; i<=c1; i++){
			R cnt=1;
			for(R j=0; j<c1; j++)
				if(i+j==c1){if(v1[c1]==v2[cnt])cnt++;}
				else if(v1[(i+j)%c1]==v2[cnt])cnt++;
			if(cnt>c2){f=1;break;}
		}
		if(f)cout<<"Yes\n";
		else cout<<"No\n";
    }
    return 0;
}
```

---

### 题解 7：题解：AT_arc154_c [ARC154C] Roller

- 作者：Galois_Field_1048576（UID 360265）
- 发布时间：2025-06-10 20:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xs930mak

爆标：本题解描述的做法的时间复杂度为 $\Theta(n)$。

将相邻相同元素收缩为一**块**。显然我们有操作则存在 $i$ 使得 $B_i = B_{i+1}$。这给出了第一个必要条件。

不难发现通过操作我们可以改变每块的块长到任意 $l_1 + l_2 + \dots + l_m = n$，所以块长无关紧要。而且各块的相对位置是（在圈上的意义下）不变的（形式化地，对应的圆排列在操作下不变），所以判断 $B$ 的块信息是否是 $A$ 的块信息的某个循环移位的子序列即可。

```cpp
i64 subseq(vector<i64> s, vector<i64> t) {
    int i = 0, j = 0, n = s.size(), m = t.size();
    for (; i < n && j < m; i++, j++) {
        while (j < m && t[j] != s[i]) j++;
        if (j == m) break;
    }
    return i == n ? j - 1 : -1;
}

pair<vector<i64>, vector<bool>> shrink(vector<i64> a) {
    vector<i64> b;
    vector<bool> d;
    i64 pre = -1;
    for (i64 x : a)
        if (x != pre)
            b.push_back(x), d.push_back(false), pre = x;
        else
            d.back() = true, pre = x;
    if (b.size() > 1 && b.front() == b.back()) b.pop_back(), d.back() = true;
    return {b, d};
}

void solve() {
    auto claim = [&](bool pred) { cout << (pred ? "Yes" : "No") << endl; };

    int n;
    cin >> n;
    vector<i64> a(n), b(n);
    for (auto &x : a) cin >> x;
    for (auto &x : b) cin >> x;
    auto [ra, da] = shrink(a);
    auto [rb, db] = shrink(b);
    if (find(db.begin(), db.end(), true) == db.end()) return claim(a == b);
    vector<i64> ra_2;
    for (int i : range(2)) ra_2.insert(ra_2.end(), ra.begin(), ra.end());
    int k = subseq(rb, ra_2);
    if (k == -1) return claim(false);
    int l = max(0, k - int(ra.size()) + 1);
    claim(subseq(rb, vector<i64>(ra_2.begin() + l, ra_2.begin() + k + 1)) !=
          -1);
}
```

---

### 题解 8：AT_arc154_c 题解

- 作者：Zhao_daodao（UID 749636）
- 发布时间：2023-05-31 11:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wkgfvc2x

# [题目传送门](https://www.luogu.com.cn/problem/AT_arc154_c)
# 题目解释
共有 $T$ 组数据，对于每组数据有两个序列 $a$，$b$。其中每一次操作为 $a_{i}=a_{i+1}$，$a_{n+1}=a_{1}$。

求 $a$ 能否转移到 $b$。
# 题目分析
操作其实可以转化为在 $a_{}$ 的后面添加一个序列中有的数。

因为操作的特殊性，所以对于 $\forall i,j,a_{i}=a_{j}$ 的序列，我们可以把这一串数当成一个数来看。

所以，我们可以将序列 $a$ 转化为长度为 $p$ 的序列 $x$。同理，序列 $b$ 就可以转化为长度为 $q$ 的序列 $y$。

+ 若这两串数的长度均为 $n$。比较这两串数的每一位是否相等，相等就输出 `Yes`，否则输出 `No`。

+ 如果这两串数的长度不相等，那么判断 $y$ 是否为 $x$ 的子序列即可。
# 参考代码
~~码风太差就不放了。~~

---

